import json
import os
import re
import sys
from pathlib import Path

import requests

try:
    from dotenv import load_dotenv

    load_dotenv(override=True)
except ImportError:
    pass

PUBLISHED_FILE = Path("data/published.json")
STATUS = os.getenv("PUBLISH_STATUS", "draft").strip() or "draft"  # "draft" or "public"
DISCLOSURE = (
    "*This article was researched and drafted with AI assistance, "
    "then reviewed before publishing.*"
)


def load_published() -> dict:
    if PUBLISHED_FILE.exists():
        return json.loads(PUBLISHED_FILE.read_text(encoding="utf-8"))
    return {}


def save_published(data: dict) -> None:
    PUBLISHED_FILE.parent.mkdir(exist_ok=True)
    PUBLISHED_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def raw_base() -> str:
    repo = os.getenv("GITHUB_REPOSITORY", "")
    return f"https://raw.githubusercontent.com/{repo}/main/posts/"


def absolutize_images(text: str) -> str:
    """Turn images/x.png into a full GitHub URL (public repos only)."""
    return re.sub(r"\]\((images/[^)\s]+)\)", lambda m: f"]({raw_base()}{m.group(1)})", text)


def with_disclosure(body: str) -> str:
    """Put the AI disclosure at the top (after the cover image)."""
    lines = body.lstrip("\n").split("\n")
    if lines and lines[0].startswith("!["):
        return "\n".join([lines[0], "", DISCLOSURE, ""] + lines[1:])
    return DISCLOSURE + "\n\n" + body



def parse_post(path: str) -> dict:
    text = Path(path).read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            for line in text[3:end].strip().splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip("\"'")
            body = text[end + 4 :].lstrip("\n")

    h1 = re.search(r"^# (.+)$", body, re.MULTILINE)
    title = meta.get("title") or (h1.group(1).strip() if h1 else Path(path).stem)
    body_no_h1 = re.sub(r"^# .+\n?", "", body, count=1, flags=re.MULTILINE)

    tags = [t.strip() for t in meta.get("keywords", "").split(",") if t.strip()]
    cover = meta.get("cover_image", "")
    return {
        "title": title,
        "description": meta.get("meta_description", ""),
        "tags": tags,
        "cover": absolutize_images(f"]({cover})")[2:-1] if cover else "",
        "body": with_disclosure(absolutize_images(body)),
        "body_no_h1": with_disclosure(absolutize_images(body_no_h1)),
    }


def publish_medium(post: dict) -> str | None:
    token = os.getenv("MEDIUM_TOKEN", "").strip()
    if not token:
        return None
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    try:
        me = requests.get("https://api.medium.com/v1/me", headers=headers, timeout=30)
        me.raise_for_status()
        user_id = me.json()["data"]["id"]

        # NEVER retry this call: a second POST would create a duplicate post.
        r = requests.post(
            f"https://api.medium.com/v1/users/{user_id}/posts",
            headers=headers,
            json={
                "title": post["title"],
                "contentFormat": "markdown",
                "content": post["body"],  # keeps the H1: Medium does not show "title" in the body
                "tags": [t[:25] for t in post["tags"][:3]],
                "publishStatus": "public" if STATUS == "public" else "draft",
            },
            timeout=60,
        )
        r.raise_for_status()
        url = r.json()["data"].get("url", "created")
        print(f"[publish] Medium ({STATUS}): {url}")
        return url
    except Exception as e:
        print(f"[publish] Medium failed: {type(e).__name__}: {e}")
        return None


def publish_devto(post: dict) -> str | None:
    key = os.getenv("DEVTO_API_KEY", "").strip()
    if not key:
        return None
    tags = [re.sub(r"[^a-z0-9]", "", t.lower()) for t in post["tags"]]
    article = {
        "title": post["title"],
        "body_markdown": post["body_no_h1"],
        "published": STATUS == "public",
        "tags": [t for t in tags if t][:4],
        "description": post["description"][:150],
    }
    if post["cover"]:
        article["main_image"] = post["cover"]
    try:
        r = requests.post(
            "https://dev.to/api/articles",
            headers={
                "api-key": key,
                "Content-Type": "application/json",
                "Accept": "application/vnd.forem.api-v1+json",
            },
            json={"article": article},
            timeout=60,
        )
        r.raise_for_status()
        url = r.json().get("url", "created")
        print(f"[publish] dev.to ({STATUS}): {url}")
        return url
    except Exception as e:
        print(f"[publish] dev.to failed: {type(e).__name__}: {e}")
        return None


def main(files: list[str]) -> None:
    if not (os.getenv("MEDIUM_TOKEN") or os.getenv("DEVTO_API_KEY")):
        sys.exit("No publishing credentials set (MEDIUM_TOKEN or DEVTO_API_KEY)")

    published = load_published()
    failed = False
    for f in files:
        key = Path(f).as_posix()
        entry = published.get(key, {})
        post = parse_post(f)

        if "medium" not in entry:
            url = publish_medium(post)
            if url:
                entry["medium"] = url
        if "devto" not in entry:
            url = publish_devto(post)
            if url:
                entry["devto"] = url

        if entry:
            published[key] = entry
            save_published(published)
        else:
            failed = True
    if failed:
        sys.exit("At least one post was not published")


if __name__ == "__main__":
    main(sys.argv[1:])