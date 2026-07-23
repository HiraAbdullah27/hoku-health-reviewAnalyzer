from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from generator import generate_blog

app = FastAPI(title="Blog Content Generator Service")


class BlogRequest(BaseModel):
    topic: str


class BlogResponse(BaseModel):
    title: str
    excerpt: str
    content: str
    tags: List[str]


@app.post("/api/ai/blog-generate", response_model=BlogResponse)
def get_blog(payload: BlogRequest):
    if not payload.topic or len(payload.topic.strip()) == 0:
        raise HTTPException(status_code=400, detail="Topic is required")
    try:
        result = generate_blog(payload.topic)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Blog generation failed: {str(e)}")


# @app.get("/")
# def health_check():
#     return {"status": "Blog service is running"}