from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from app.engine import SemanticSearchEngine

app = FastAPI(
    title="Semantic Search API",
    description="Semantic search system with fuzzy clustering and semantic cache built by Ayushman Patel.",
    version="1.0",
)
engine = SemanticSearchEngine()


class QueryRequest(BaseModel):
    query: str


@app.get("/")
def home():

    return {"message": "Semantic Search API running"}


@app.post("/query")
def query(request: QueryRequest):

    response = engine.search(request.query)

    return response


@app.get("/cache/stats")
def cache_stats():

    return engine.cache.stats()


@app.delete("/cache")
def clear_cache():

    engine.cache.clear()

    return {"message": "cache cleared"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)