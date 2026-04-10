# Data Design — SupportGenie (Dataset Datasheet)

> *Completed example of the [Dataset Datasheet template](../../templates/04-dataset-datasheet.md),
> covering the [data engineering](../../docs/02-data-engineering.md) stage.*

| Field | Value |
| --- | --- |
| Version | kb-2026.03 (index hash `a91f…`) |
| Owner | Dana Cho, Data Engineer |
| Last updated | 2026-03-02 |
| Sensitivity | Internal (KB) + Public (docs); **no customer PII** |

## 1. Motivation
The knowledge corpus SupportGenie retrieves from. Its quality sets the ceiling on answer
quality, so it is treated as a first-class, versioned artifact.

## 2. Composition
- **Instance =** one retrievable **chunk** of a KB article or doc page, with metadata.
- **Sources & size:** 12,400 documents → **84,900 chunks** after processing.
  - Public product docs: 7,200 docs
  - Internal KB / troubleshooting: 4,100 docs
  - Release notes & changelogs: 1,100 docs
- **Chunk schema:** `chunk_id, doc_id, title, url, section_path, text, token_count,
  source_type, last_updated, embedding[1536]`.
- **Evaluation split:** a frozen **test set of 420 question→answer cases** with gold source
  doc_ids, curated by support SMEs and stratified by topic (see [Evaluation](05-evaluation-report.md)).

## 3. Collection
- **Sources:** docs CMS export, KB database, changelog repo.
- **How:** nightly batch export + an on-publish webhook for near-real-time updates.
- **Time range:** all currently-published content; superseded versions excluded.
- **Licensing:** ACME-owned content; internal KB restricted to internal/agent surfaces.

## 4. Quality
| Dimension | Check | Result |
| --- | --- | --- |
| Completeness | required fields non-null | 99.8% (212 chunks dropped: empty body) |
| Accuracy | SME spot-check of 100 chunks | 98% faithful to source |
| Consistency | schema + encoding validation | pass after boilerplate strip |
| Duplication | near-dup cosine > 0.97 collapsed | 3,100 near-dups removed |
| Timeliness | `last_updated` freshness | 96% updated < 90 days |

*Surprises from EDA:* navigation/boilerplate inflated early chunks → added an HTML boilerplate
stripper; long API-reference tables needed structure-aware chunking to avoid splitting rows.

## 5. Preprocessing
Reproducible pipeline in [`src/ingestion/`](../src/ingestion):
1. **Load + parse** (HTML/Markdown) → strip boilerplate, preserve headings/tables.
2. **Chunk**: structure-aware, ~512 tokens, 12% overlap, never split a table row.
3. **Embed**: `text-embedding-3-large`.
4. **Index**: upsert into pgvector with a BM25 text index over `text` + metadata.
- Reruns are idempotent and keyed by `doc_id` + content hash.

## 6. Privacy & governance
- **PII:** none by policy; an ingestion scan blocks docs flagged with customer PII.
- **Retention:** index mirrors published content; deletions propagate within 24h.
- **Access control:** ingestion uses a read-only managed identity; internal chunks are tagged
  `source_type=internal` and filtered out for unauthenticated help-center traffic.
- **Lineage:** every chunk traces to `doc_id` + source export timestamp; every answer cites
  the chunks used.

## 7. Representativeness & bias
The test set is stratified across the top topic clusters (billing, networking, deployment,
auth, quotas, incidents) to avoid over-fitting to high-volume topics. Known gap: sparse
coverage of newly launched features until docs catch up → monitored as a freshness risk.

## 8. Recommended / not recommended uses
- ✅ Grounding customer/agent answers with citations.
- ⛔ Training a model on internal KB content; answering account-specific questions requiring PII.
