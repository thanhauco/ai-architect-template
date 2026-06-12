"""Build the knowledge index from source documents (the offline RAG phase).

Run it:

    python src/ingestion/build_index.py

It loads the sample KB under ``sample-project/data/sample_kb/``, chunks each document, and
writes ``data/index/index.jsonl``. In production this step would also compute embeddings and
upsert into pgvector (see [ADR-0002](../../docs/adr/0002-vector-store-selection.md)); here the
"index" is just the chunk records, and similarity is computed at query time by the local
retriever.
"""

from __future__ import annotations

import json
import sys
from dataclasses import asdict
from pathlib import Path

# Make `src` importable when run as a script.
SRC = Path(__file__).resolve().parents[1]
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from common.types import Chunk  # noqa: E402
from ingestion.chunking import chunk_document  # noqa: E402

PROJECT_ROOT = Path(__file__).resolve().parents[2]
KB_DIR = PROJECT_ROOT / "data" / "sample_kb"
INDEX_PATH = PROJECT_ROOT / "data" / "index" / "index.jsonl"


def _parse_front_matter(raw: str) -> tuple[dict, str]:
    """Parse the minimal ``---`` front matter used by the sample KB files."""
    meta: dict[str, str] = {}
    body = raw
    if raw.startswith("---"):
        _, fm, body = raw.split("---", 2)
        for line in fm.strip().splitlines():
            if ":" in line:
                key, _, value = line.partition(":")
                meta[key.strip()] = value.strip()
    return meta, body.strip()


def load_kb_documents(kb_dir: Path = KB_DIR) -> list[dict]:
    """Load and parse every Markdown document in the KB directory."""
    docs = []
    for path in sorted(kb_dir.glob("*.md")):
        meta, body = _parse_front_matter(path.read_text(encoding="utf-8"))
        docs.append(
            {
                "doc_id": meta.get("doc_id", path.stem),
                "title": meta.get("title", path.stem),
                "url": meta.get("url", f"https://docs.acme.cloud/{path.stem}"),
                "source_type": meta.get("source_type", "public"),
                "body": body,
            }
        )
    return docs


def build_chunks(kb_dir: Path = KB_DIR) -> list[Chunk]:
    chunks: list[Chunk] = []
    for doc in load_kb_documents(kb_dir):
        chunks.extend(
            chunk_document(
                doc_id=doc["doc_id"],
                title=doc["title"],
                url=doc["url"],
                body=doc["body"],
                source_type=doc["source_type"],
            )
        )
    return chunks


def main() -> None:
    chunks = build_chunks()
    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    with INDEX_PATH.open("w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(asdict(c)) + "\n")
    docs = {c.doc_id for c in chunks}
    print(f"Ingested {len(docs)} documents into {len(chunks)} chunks.")
    print(f"Wrote index -> {INDEX_PATH.relative_to(PROJECT_ROOT)}")
    # STUB: production also computes embeddings here and upserts into pgvector.


if __name__ == "__main__":
    main()
