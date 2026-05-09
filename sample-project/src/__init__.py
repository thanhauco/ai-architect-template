"""SupportGenie sample skeleton.

A readable, dependency-light reference implementation of the RAG system described in
``sample-project/docs``. The retrieval, reranking, and generation steps use simple local
stand-ins (marked ``# STUB:``) so the whole thing runs on the standard library — the point is
to show the *shape* of the system and, above all, the **evaluation harness** that embodies the
[Harness & Loop Engineering](../../docs/patterns/harness-and-loop-engineering.md) pattern.

Replace the stubs with real embeddings, a pgvector index, a cross-encoder reranker, and a
hosted LLM to make it production-grade. The interfaces stay the same.
"""
