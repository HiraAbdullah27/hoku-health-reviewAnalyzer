from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from analyzer import analyze_sentiment

app = FastAPI(title="Sentiment Analysis Service")


class SentimentRequest(BaseModel):
    review: str


class SentimentResponse(BaseModel):
    sentiment: str
    score: int
    keywords: List[str]
    rating: int


@app.post("/api/ai/sentiment", response_model=SentimentResponse)
def get_sentiment(payload: SentimentRequest):
    if not payload.review or len(payload.review.strip()) == 0:
        raise HTTPException(status_code=400, detail="Review text is required")

    try:
        result = analyze_sentiment(payload.review)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Sentiment analysis failed: {str(e)}")


# @app.get("/")
# def health_check():
#     return {"status": "Sentiment service is running"}