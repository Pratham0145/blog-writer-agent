import base64
import json
import re
import textwrap
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # headless, needed for cloud runs
import matplotlib.pyplot as plt
import requests
from PIL import Image, ImageDraw, ImageFont

from src.llm import ask_llm

IMAGES_DIR = Path("posts/images")


# ---------- helpers ----------
def extract_title(post: str, topic: str) -> str:
    m = re.search(r"^title:\s*(.+)$", post, re.MULTILINE)
    if m:
        return m.group(1).strip().strip("\"'")
    m = re.search(r"^# (.+)$", post, re.MULTILINE)
    return m.group(1).strip() if m else topic


def parse_json(text: str) -> dict:
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        return {}
    try:
        return json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return {}


def clean_caption(text: str) -> str:
    return re.sub(r"[\[\]\n]", " ", text or "").strip()


# ---------- planning ----------
def plan_visuals(post: str) -> dict:
    prompt = (
        f"Blog post:\n{post}\n\n"
        "Decide which visuals would genuinely help readers. Reply with ONLY valid JSON "
        "in exactly this shape:\n"
        '{"diagram": null or {"caption": "...", "after_heading": "<exact ## heading text>", '
        '"mermaid": "<code>"}, '
        '"chart": null or {"caption": "...", "after_heading": "<exact ## heading text>", '
        '"kind": "bar" or "line", "labels": ["..."], "values": [1, 2, 3], "y_label": "..."}}\n\n'
        "Rules:\n"
        "- diagram: only if it explains a process, architecture or comparison. "
        "Mermaid must start with 'flowchart LR' or 'flowchart TD', max 8 nodes, written like "
        "A[Short label] --> B[Short label]. Labels may only use letters, numbers and spaces "
        "(no brackets, quotes, colons or symbols inside labels).\n"
        "- chart: only if the post itself contains at least 3 comparable numbers. Use ONLY "
        "numbers that appear in the post. Never invent or estimate data.\n"
        "- Use null for anything not clearly useful. Both null is fine."
    )
    answer = ask_llm(prompt, system="You are a visual editor. Reply with JSON only.")
    return parse_json(answer)


# ---------- rendering ----------
def render_diagram(code: str, out_path: Path) -> bool:
    code = code.strip()
    if not code.startswith("flowchart"):
        return False
    encoded = base64.urlsafe_b64encode(code.encode("utf-8")).decode("ascii")
    url = f"https://mermaid.ink/img/{encoded}?type=png&bgColor=white"
    for attempt in range(2):
        try:
            r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
            if r.status_code == 200 and r.content[:4] == b"\x89PNG":
                out_path.write_bytes(r.content)
                return True
            print(f"[visuals] diagram render failed: HTTP {r.status_code}")
        except requests.RequestException as e:
            print(f"[visuals] diagram request error: {e}")
        time.sleep(2)
    return False


def render_chart(chart: dict, post: str, out_path: Path) -> bool:
    labels, values = chart.get("labels"), chart.get("values")
    if not isinstance(labels, list) or not isinstance(values, list):
        return False
    if len(labels) != len(values) or len(values) < 3:
        return False
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in values):
        return False

    # Anti-hallucination: every value must literally appear in the post
    post_numbers = set(re.findall(r"\d+(?:\.\d+)?", post.replace(",", "")))
    if not all(f"{v:g}" in post_numbers for v in values):
        print("[visuals] chart skipped: values not found in the post text")
        return False

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
    if chart.get("kind") == "line":
        ax.plot(labels, values, marker="o", color="#2563eb", linewidth=2)
    else:
        ax.bar(labels, values, color="#2563eb")
    ax.set_ylabel(chart.get("y_label", ""))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    plt.xticks(rotation=20, ha="right")
    fig.tight_layout()
    fig.savefig(out_path)
    plt.close(fig)
    return True


def _font(size: int):
    for name in ("DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)


def make_cover(title: str, out_path: Path) -> None:
    w, h = 1200, 630
    img = Image.new("RGB", (w, h))
    draw = ImageDraw.Draw(img)
    top, bottom = (17, 24, 39), (37, 99, 235)
    for y in range(h):  # vertical gradient
        t = y / h
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (w, y)], fill=color)

    lines = textwrap.wrap(title, width=26)[:4]
    font = _font(64)
    line_h = 84
    y = (h - len(lines) * line_h) // 2
    for line in lines:
        draw.text((70, y), line, font=font, fill="white")
        y += line_h
    img.save(out_path)


# ---------- inserting into markdown ----------
def insert_after_heading(text: str, heading: str, snippet: str) -> str:
    lines = text.split("\n")
    target = (heading or "").strip().lstrip("#").strip().lower()
    idx = None
    for i, line in enumerate(lines):
        if line.startswith("## ") and line[3:].strip().lower() == target:
            idx = i
            break
    if idx is None:  # fallback: first section heading
        for i, line in enumerate(lines):
            if line.startswith("## "):
                idx = i
                break
    if idx is None:
        return text + "\n\n" + snippet

    j = idx + 1
    while j < len(lines) and not lines[j].strip():
        j += 1
    while j < len(lines) and lines[j].strip():  # skip the first paragraph
        j += 1
    lines[j:j] = ["", snippet, ""]
    return "\n".join(lines)


def add_cover(text: str, cover_rel: str, title: str) -> str:
    alt = clean_caption(title)
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            close = end + 4
            front = text[:end] + f"\ncover_image: {cover_rel}" + text[end:close]
            return front + f"\n\n![{alt}]({cover_rel})" + text[close:]
    return f"![{alt}]({cover_rel})\n\n" + text


# ---------- main entry ----------
def add_visuals(topic: str, post: str, basename: str) -> str:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    title = extract_title(post, topic)
    result = post

    plan = plan_visuals(post)

    diagram = plan.get("diagram")
    if isinstance(diagram, dict) and diagram.get("mermaid"):
        path = IMAGES_DIR / f"{basename}-diagram.png"
        if render_diagram(diagram["mermaid"], path):
            cap = clean_caption(diagram.get("caption", "Diagram"))
            snippet = f"![{cap}](images/{path.name})\n*{cap}*"
            result = insert_after_heading(result, diagram.get("after_heading", ""), snippet)
            print("[visuals] diagram added")

    chart = plan.get("chart")
    if isinstance(chart, dict):
        path = IMAGES_DIR / f"{basename}-chart.png"
        if render_chart(chart, post, path):
            cap = clean_caption(chart.get("caption", "Chart"))
            snippet = f"![{cap}](images/{path.name})\n*{cap}*"
            result = insert_after_heading(result, chart.get("after_heading", ""), snippet)
            print("[visuals] chart added")

    cover = IMAGES_DIR / f"{basename}-cover.png"
    make_cover(title, cover)
    result = add_cover(result, f"images/{cover.name}", title)
    print("[visuals] cover added")
    return result