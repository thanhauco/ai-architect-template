"""FastAPI surface for SupportGenie.

This is a thin HTTP wrapper around ``pipeline.answer`` — the interface documented in the
[Solution Design](../../docs/02-solution-design.md). Run it with::

    uvicorn api.app:app --reload   # (from the src/ directory, with fastapi installed)

The evaluation harness does NOT need this server — it calls ``pipeline.answer`` directly — so
you can explore the system end to end with zero external dependencies.
"""

from __future__ import annotations

from api.pipeline import answer as answer_question

try:
    from fastapi import FastAPI
    from pydantic import BaseModel
except ImportError as exc:  # pragma: no cover - server deps are optional for the skeleton
    raise SystemExit(
        "FastAPI is optional for this skeleton. Install it with `pip install -r requirements.txt` "
        "to run the API, or just use the evaluation harness (no server needed)."
    ) from exc


app = FastAPI(title="SupportGenie", version="1.4.0-skeleton")


class AskRequest(BaseModel):
    question: str
    channel: str = "help_center"
    locale: str = "en"


class CitationModel(BaseModel):
    doc_id: str
    title: str
    url: str


class AskResponse(BaseModel):
    answer: str
    citations: list[CitationModel]
    confident: bool
    handoff: bool
    model_version: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest) -> AskResponse:
    a = answer_question(req.question, channel=req.channel, locale=req.locale)
    return AskResponse(
        answer=a.text,
        citations=[CitationModel(doc_id=c.doc_id, title=c.title, url=c.url) for c in a.citations],
        confident=a.confident,
        handoff=a.handoff,
        model_version=a.model_version,
    )
