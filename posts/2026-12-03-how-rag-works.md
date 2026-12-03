---
title: How Retrieval‑Augmented Generation (RAG) Works
meta_description: Learn how Retrieval‑Augmented Generation (RAG) combines a large language model with an external knowledge base to deliver fluent, factual, source‑cited answers.
keywords: Retrieval‑Augmented Generation, RAG, large language model, vector database, AI chatbot
cover_image: images/2026-12-03-how-rag-works-cover.png
---

![How Retrieval‑Augmented Generation (RAG) Works](images/2026-12-03-how-rag-works-cover.png)

# How Retrieval‑Augmented Generation (RAG) Works  

When you ask a chatbot a question, you expect an answer that is both fluent and factual. Retrieval‑Augmented Generation (RAG) makes that possible by pairing a large language model (LLM) with an external knowledge base. The result is an “open‑book” system that can retrieve the right information on the fly, stay up‑to‑date, and point to the source of every claim.

## What Is RAG?  

RAG augments a generative model with a searchable repository of documents. Instead of storing every fact inside the model, the knowledge remains external, so it can be refreshed without retraining the LLM【source: https://www.ibm.com/think/topics/retrieval-augmented-generation】.

## The Three‑Step Loop  

The core of every RAG system is a simple three‑step loop — **retrieve, augment, generate**【source: https://newsletter.systemdesign.one/p/how-rag-works】.

![RAG three‑step loop: retrieve, augment, generate](images/2026-12-03-how-rag-works-diagram.png)
*RAG three‑step loop: retrieve, augment, generate*


1. **User query arrives** – The question is received.  
2. **Retrieval** – A retriever searches the knowledge base, pulls the most relevant text chunks, and returns them together with the original query.  
3. **Generation** – The LLM consumes both the query and the retrieved context, then produces a grounded response.

Because the LLM never learns the facts directly, the knowledge stays external and can be updated independently of the model.

## Offline Ingestion: Building the Vector Index  

Before the system can answer anything, it must ingest the source material. This offline pipeline runs once or on a regular schedule:

| Step | Description |
|------|-------------|
| **Chunking** | Raw documents are split into bite‑sized pieces of **256‑1024 tokens**【source: https://bigdataboutique.com/blog/rag-architecture-explained-how-retrieval-augmented-generation-works#when-not-to-use-rag】. |
| **Embedding** | Each chunk is transformed into a dense vector with a text‑embedding model such as **OpenAI `text‑embedding‑3‑large`** or **Cohere `embed‑v4`**【source: https://bigdataboutique.com/blog/rag-architecture-explained-how-retrieval-augmented-generation-works#when-not-to-use-rag】. |
| **Vector storage** | Vectors are saved in a vector database that supports approximate nearest‑neighbor (ANN) search. Popular options include **Pinecone, Weaviate, Qdrant, OpenSearch, Elasticsearch, Milvus**【source: https://bigdataboutique.com/blog/rag-architecture-explained-how-retrieval-augmented-generation-works#when-not-to-use-rag】. |

Embedding provides the “semantic glue” that lets the system find text based on meaning rather than keyword overlap【source: https://newsletter.systemdesign.one/p/how-rag-works】.

## Online Retrieval: Finding Context at Query Time  

When a user asks a question, the following online steps occur:

1. **Query embedding** – The question is encoded with the same embedding model used for the document chunks.  
2. **ANN search** – An approximate nearest‑neighbor lookup returns the **top‑k** most similar chunks from the vector DB.  
3. **Prompt augmentation** – The retrieved chunks are inserted into the LLM prompt as context.  
4. **Answer generation** – The LLM crafts a response anchored in the supplied documents.

A useful variant called **HyDE (Hypothetical Document Embeddings)** first asks the LLM to draft a “hypothetical answer.” That draft is then embedded and used for the ANN search, often yielding vectors that are closer to the true answer than the original short query【source: https://bigdataboutique.com/blog/rag-architecture-explained-how-retrieval-augmented-generation-works#when-not-to-use-rag】.

## Core Components of a Production RAG Service  

A robust RAG deployment typically consists of four parts:

1. **Knowledge base** – The curated collection of documents the system can draw from.  
2. **Retriever** – The combination of embedding model and ANN search that locates relevant chunks.  
3. **Integration layer** – Orchestrates the workflow (query → embed → search → prompt construction).  
4. **Generative LLM** – Produces the final answer using both the user query and the retrieved context.

This architecture transforms “open‑book” retrieval into a **production‑ready AI service** that can be updated continuously, keep answers traceable to their sources, and avoid the brittleness of embedding every fact directly into the model【source: https://www.linkedin.com/pulse/how-rag-works-deep-dive-ritika-nigam-f4tyc】.

## Conclusion  

Retrieval‑Augmented Generation bridges the best of two worlds: the fluency of large language models and the accuracy of a searchable knowledge base. By chunking documents, embedding them into dense vectors, and using ANN search at query time, RAG delivers answers that are articulate, grounded, and source‑cited. Because the knowledge stays external, you can keep information fresh, audit sources, and scale without retraining the LLM. Whether you’re building a customer‑support bot, a research assistant, or any “open‑book” AI, mastering the three‑step loop, the offline ingestion pipeline, and the online retrieval flow is the first step toward a reliable, up‑to‑date conversational experience.