from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from generator import generate_faqs

app = FastAPI(title="FAQ Generator Service")


class FAQRequest(BaseModel):
    category: str
    count: int = 5


class FAQItem(BaseModel):
    question: str
    answer: str


class FAQResponse(BaseModel):
    faqs: List[FAQItem]


@app.post("/api/ai/faq", response_model=FAQResponse)
def get_faqs(payload: FAQRequest):
    if not payload.category or len(payload.category.strip()) == 0:
        raise HTTPException(status_code=400, detail="Category is required")
    try:
        result = generate_faqs(payload.category, payload.count)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"FAQ generation failed: {str(e)}")


# @app.get("/")
# def health_check():
#     return {"status": "FAQ service is running"}