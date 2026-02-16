# Dataset Datasheet — `<Dataset Name>`

> *The output of [data engineering](../docs/02-data-engineering.md). One datasheet per dataset or
> corpus. Inspired by "Datasheets for Datasets" (Gebru et al.).*

| Field | Value |
| --- | --- |
| Version | `<v1.0 / hash>` |
| Owner | `<name/team>` |
| Last updated | `<YYYY-MM-DD>` |
| Sensitivity | `<public / internal / confidential / regulated / PII>` |

## 1. Motivation
- **Purpose:** *What is this dataset for? What task does it support?*
- **Created by:** `<who/why>`

## 2. Composition
- **What does an instance represent?** `<a document chunk / a labeled row / a Q&A pair>`
- **Size:** `<count, volume>`
- **Fields / schema:** `<list key fields and types>`
- **Labels:** `<source and method, if any>`
- **Splits:** `<train/val/test counts and how split (by time/entity)>`

## 3. Collection
- **Sources:** `<systems, documents, APIs, vendors>`
- **How collected:** `<query, export, scrape, generated>`
- **Time range:** `<from – to>`
- **Consent / licensing:** `<rights to use for this purpose>`

## 4. Quality
| Dimension | Check | Result |
| --- | --- | --- |
| Completeness | `<null rates>` | `<...>` |
| Accuracy | `<spot-check vs. source>` | `<...>` |
| Consistency | `<validation rules>` | `<...>` |
| Duplication | `<dedup method>` | `<...>` |
| Timeliness | `<freshness>` | `<...>` |

*Known issues / surprises from EDA:* `<...>`

## 5. Preprocessing
*How raw data became this dataset. Link to the reproducible pipeline (code).*

- `<cleaning, normalization, chunking, embedding, …>`
- Pipeline: `<path/repo>`

## 6. Privacy & governance
- **PII present?** `<yes/no — which fields, how handled (mask/exclude/encrypt)>`
- **Retention / deletion:** `<policy>`
- **Access control:** `<who, least-privilege>`
- **Lineage:** `<how to trace a record back to its source>`

## 7. Representativeness & bias
*Does the data reflect the production distribution? Known gaps or skews? Implications for
[fairness](../docs/08-responsible-ai-governance.md).*

`<...>`

## 8. Recommended / not recommended uses
- ✅ `<appropriate uses>`
- ⛔ `<inappropriate uses>`

---
*Example: [SupportGenie Data Design](../sample-project/docs/03-data-design.md).*
