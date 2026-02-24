from fastapi import APIRouter, Query
from typing import List

router = APIRouter()

@router.get("/semantic-search")
def semantic_search(query: str = Query(...)):
    results = [
        {"title": "BERT for Science", "score": 0.89},
        {"title": "AI in Research Analysis", "score": 0.78}
    ]
    return {"query": query, "results": results}
