from fastapi import FastAPI
from routers import projects, ai

app = FastAPI()

app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(ai.router, prefix="/ai", tags=["ai"])

@app.get("/")
def read_root():
    return {"message": "LibraryOcean backend is live"}
