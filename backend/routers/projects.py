from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class Project(BaseModel):
    id: int
    title: str
    description: str

projects_db = [
    {"id": 1, "title": "AI Research", "description": "Exploring BERT models for literature."},
    {"id": 2, "title": "Reproducibility Score", "description": "Scoring scientific papers using ML."}
]

@router.get("/", response_model=List[Project])
def get_projects():
    return projects_db
