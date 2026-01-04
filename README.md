# AI Architecture Mastery

> A complete, opinionated reference for designing, building, shipping, and operating
> production AI systems — with reusable documentation, battle-tested templates, and a
> single end-to-end sample project that walks through **every stage** of the AI project
> lifecycle.

This repository is built for **AI architects, ML/AI engineers, and tech leads** who need
a dependable starting point for real projects. Instead of scattered blog posts, it gives
you one coherent system:

- **Concepts** — what each lifecycle stage is and how to do it well.
- **Reference architectures** — proven shapes for classic ML, RAG, agentic, and fine-tuning systems.
- **Templates** — copy-paste documents (charters, ADRs, model cards, runbooks, checklists).
- **A worked example** — *SupportGenie*, a RAG-based support assistant that fills in every
  template and demonstrates every stage from idea to operations.

---

## Who this is for

| Role | What you get |
| --- | --- |
| **AI / Solution Architect** | Reference architectures, decision records, trade-off guidance. |
| **ML / AI Engineer** | Lifecycle playbooks, evaluation patterns, a runnable sample skeleton. |
| **Tech Lead / EM** | Charters, risk assessments, runbooks, and a governance checklist. |
| **PM / Stakeholder** | Plain-language framing of scope, risk, and success metrics. |

---

## Repository map

```text
ai-architect-template/
├── docs/                  # The knowledge base: lifecycle, architecture, patterns
│   ├── 00-ai-project-lifecycle.md
│   ├── 01-problem-framing.md
│   ├── 02-data-engineering.md
│   ├── 03-experimentation.md
│   ├── 04-model-development.md
│   ├── 05-evaluation.md
│   ├── 06-deployment-mlops.md
│   ├── 07-monitoring-observability.md
│   ├── 08-responsible-ai-governance.md
│   ├── architecture/      # Reference architectures (classic ML, RAG, agentic, fine-tuning)
│   └── patterns/          # Cross-cutting patterns (harness & loop engineering, prompting,
│                          #   evaluation, cost, security)
├── templates/             # Reusable, fill-in-the-blank project documents
└── sample-project/        # SupportGenie: one project that exercises every stage
    ├── docs/              # Every template, filled in for a real scenario
    └── src/               # Minimal, readable code skeleton (ingestion → API → eval)
```

---

## How to use this repo

### 1. Learn the lifecycle
Start at [docs/00-ai-project-lifecycle.md](docs/00-ai-project-lifecycle.md) and read the
numbered stage guides in order. Each stage answers: *what it is, why it matters, how to do
it, what "good" looks like, and common failure modes.*

### 2. Pick an architecture
Browse [docs/architecture/](docs/architecture/README.md) and choose the shape that matches
your problem — classic ML, retrieval-augmented generation (RAG), agentic, or fine-tuning.

### 3. Copy the templates
Head to [templates/](templates/README.md) and copy the documents you need into your own
project. They are written to be filled in quickly and reviewed easily.

### 4. Study the worked example
Open [sample-project/](sample-project/README.md). *SupportGenie* shows what each template
looks like when completed for a real RAG assistant, plus a code skeleton you can adapt.

---

## The AI project lifecycle at a glance

```mermaid
flowchart LR
    A[1. Problem Framing] --> B[2. Data Engineering]
    B --> C[3. Experimentation]
    C --> D[4. Model Development]
    D --> E[5. Evaluation]
    E --> F[6. Deployment / MLOps]
    F --> G[7. Monitoring & Observability]
    G -. feedback .-> A
    H[8. Responsible AI & Governance] -.- A
    H -.- C
    H -.- E
    H -.- G
```

Responsible AI and governance are **not a final gate** — they run across every stage.

> **Featured deep-dive — [Harness & Loop Engineering](docs/patterns/harness-and-loop-engineering.md):**
> the reusable evaluation *harness* plus the feedback *loops* (inner/outer loop and the data
> flywheel) that make an AI system improve every week. It is the thread connecting
> experimentation, evaluation, deployment, and monitoring — arguably the most important
> capability a serious AI team builds.

---

## Design principles

1. **Start from the decision, not the model.** Frame the business decision the system
   improves before choosing any technique.
2. **Evaluation is the product.** If you cannot measure quality, you cannot ship or improve it.
3. **Boring infrastructure, interesting models.** Keep the platform predictable so the
   modeling work can be experimental.
4. **Engineer the loop, not just the model.** Build the evaluation harness and feedback
   loops that let the system improve continuously — see
   [Harness & Loop Engineering](docs/patterns/harness-and-loop-engineering.md).
5. **Documents are interfaces.** Charters, ADRs, model cards, and runbooks let teams move
   fast without re-litigating decisions.
6. **Responsible by default.** Privacy, safety, and accountability are designed in, not added later.

---

## Quick start

```bash
# Clone and explore
git clone <your-fork-url> ai-architect-template
cd ai-architect-template

# Read the lifecycle overview
code docs/00-ai-project-lifecycle.md

# Copy a template into your project
cp templates/01-project-charter.md /path/to/your/project/docs/
```

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and PRs that improve clarity, add patterns,
or extend the sample project are welcome.

## License

Released under the [MIT License](LICENSE).
