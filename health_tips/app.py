from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from generator import generate_health_tip

app = FastAPI(title="Health Tips Generator Service")


class HealthTipRequest(BaseModel):
    category: str = "general"


class HealthTipResponse(BaseModel):
    tip: str
    category: str


@app.post("/api/ai/health-tips", response_model=HealthTipResponse)
def get_health_tip(payload: HealthTipRequest):
    try:
        result = generate_health_tip(payload.category)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Health tip generation failed: {str(e)}")


# @app.get("/")
# def health_check():
#     return {"status": "Health Tips service is running"}