import os

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException, Query, status
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI(title="AI API Launchpad")

docs = {}
next_id = 1
API_KEY = os.getenv("API_KEY")


class DocumentCreate(BaseModel):
    title: str = Field(..., min_length=1)
    content: str = Field(..., min_length=1)
    tags: list[str] = Field(default_factory=list)


class PredictRequest(BaseModel):
    text: str = Field(..., min_length=1)


def verify_api_key(x_api_key: str | None = Header(default=None)):
    if not API_KEY:
        raise HTTPException(status_code=500, detail="API_KEY not configured")
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="unauthorized")


@app.get("/health")
def health():
    return {"status": "ok", "framework": "fastapi"}


@app.post("/documents", status_code=status.HTTP_201_CREATED)
def create_document(payload: DocumentCreate):
    global next_id
    doc_id = next_id
    next_id += 1
    doc = {"id": doc_id, **payload.model_dump()}
    docs[doc_id] = doc
    return doc


@app.get("/documents")
def list_documents(tag: str | None = Query(default=None)):
    if tag:
        return [d for d in docs.values() if tag.lower() in [t.lower() for t in d["tags"]]]
    return list(docs.values())


@app.delete("/documents/{doc_id}")
def delete_document(doc_id: int):
    if doc_id not in docs:
        raise HTTPException(status_code=404, detail="document not found")
    deleted = docs.pop(doc_id)
    return {"deleted": deleted}


@app.post("/predict", dependencies=[Depends(verify_api_key)])
def predict(payload: PredictRequest):
    score = min(round(len(payload.text.split()) / 10, 2), 1.0)
    return {"text": payload.text, "relevance_score": score}
