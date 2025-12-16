# 02 · Data Engineering

> **Purpose:** Source, understand, prepare, and govern the data the system depends on — so
> that everything downstream is built on something trustworthy.

For classic ML this means features and labels. For GenAI this means the **knowledge corpus**,
the retrieval index, and any fine-tuning or evaluation datasets. The discipline is the same.

## Why it matters

> "Garbage in, garbage out" is the oldest law in the field, and it still decides most
> projects. Most quality problems trace back to data, not models.

- Data quality sets a ceiling on model quality.
- Data leakage produces models that look great offline and fail in production.
- Ungoverned data creates privacy, compliance, and security liabilities.

## Key activities

### 1. Source and inventory
- Identify every source (databases, logs, documents, APIs, third parties).
- Record ownership, refresh cadence, licensing, and access controls.
- Note whether data is allowed to be used for this purpose (consent, contracts, regulation).

### 2. Understand the data (EDA)
- Profile distributions, missingness, cardinality, and outliers.
- Check label quality and balance for supervised tasks.
- For text corpora: language mix, document lengths, duplication, format consistency.
- Document findings in a [Dataset Datasheet](../templates/04-dataset-datasheet.md).

### 3. Clean and prepare
- Handle missing values, duplicates, and obvious errors deliberately (not silently).
- Normalize formats, units, encodings, and timestamps.
- For documents: strip boilerplate, fix encoding, preserve structure (headings, tables).

### 4. Transform for the approach
- **Classic ML:** feature engineering, encoding, scaling; define a feature pipeline that
  runs identically at train and serve time (avoid training/serving skew).
- **RAG:** chunk documents, attach metadata, generate embeddings, build the vector index.
  Chunking strategy is a *first-class* design decision — see [RAG architecture](architecture/rag.md).
- **Fine-tuning:** assemble instruction/response pairs; deduplicate; balance; hold out a
  clean evaluation split.

### 5. Split carefully
- Create train / validation / test splits **before** experimentation and freeze the test set.
- Split by the right unit (user, time, document) to prevent leakage.
- For temporal problems, split by time so you evaluate on the future, not a shuffled past.

### 6. Govern and secure
- Classify sensitivity (public, internal, confidential, regulated, PII).
- Apply minimization: collect and retain only what you need.
- Track lineage so you can answer "where did this prediction's data come from?"
- Define retention and deletion policies.

## Data quality dimensions

| Dimension | Question | Example check |
| --- | --- | --- |
| Accuracy | Is it correct? | Spot-check against source of truth |
| Completeness | Is anything missing? | Null rates per field |
| Consistency | Does it agree with itself? | Cross-field validation rules |
| Timeliness | Is it fresh enough? | Max age vs. refresh cadence |
| Validity | Does it match expected format? | Schema / type / range checks |
| Uniqueness | Are there duplicates? | Dedup on natural keys |

## What "good" looks like

- [ ] Every source is inventoried with owner, license, and refresh cadence.
- [ ] Sensitive fields are classified and handled (masked, encrypted, or excluded).
- [ ] EDA findings are documented; surprises are explained.
- [ ] A reproducible preparation pipeline exists (code, not manual steps).
- [ ] Train/val/test splits are frozen and leak-free.
- [ ] A [Dataset Datasheet](../templates/04-dataset-datasheet.md) is written for each dataset.
- [ ] Data access follows least-privilege.

## Anti-patterns

| Anti-pattern | Why it hurts | Instead |
| --- | --- | --- |
| Manual, one-off cleaning | Not reproducible; breaks silently | Codify a pipeline |
| Leaky features (using the future / the label) | Great offline, fails live | Split by time/entity; audit features |
| Shuffling time series | Trains on the future | Temporal split |
| Ignoring data drift at the source | Model rots quietly | Monitor input distributions (stage 07) |
| Hoarding PII "just in case" | Compliance and breach risk | Data minimization |

## Artifacts

- **[Dataset Datasheet](../templates/04-dataset-datasheet.md)** — one per dataset/corpus.
- A versioned, reproducible **data preparation pipeline** (code).

See a completed example: [SupportGenie Data Design](../sample-project/docs/03-data-design.md).

---

Previous: **[← 01 · Problem Framing](01-problem-framing.md)** · Next: **[03 · Experimentation →](03-experimentation.md)**
