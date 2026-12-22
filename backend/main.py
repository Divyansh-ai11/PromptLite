

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal
from google.genai import errors

from pipeline import optimize_prompt


app = FastAPI(
    title="PromptLite API",
    description="AI-powered Prompt Optimization API",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"chrome-extension://.*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class OptimizeRequest(BaseModel):
    prompt: str = Field(..., min_length=5, max_length=10000)
    mode: Literal["light", "balanced", "aggressive"] = "balanced"


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "PromptLite"
    }


@app.post("/optimize")
def optimize(request: OptimizeRequest):
    try:
        result = optimize_prompt(
            prompt=request.prompt,
            mode=request.mode
        )
        return result

    except errors.ServerError as e:
        if e.code == 503:
            raise HTTPException(
                status_code=503,
                detail="Gemini is temporarily experiencing high demand. Please try again later."
            )

        raise HTTPException(
            status_code=502,
            detail="Gemini service is temporarily unavailable."
        )

    except Exception as e:
        print("OPTIMIZATION ERROR:", repr(e))
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
