from fastapi import FastAPI

from app.extractor import extract_record
from app.schemas import ExtractionRequest, ExtractionResponse


app = FastAPI(
    title="LangChain Structured Data Extraction API",
    description="Extract validated structured business records from unstructured text using LangChain.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "LangChain Structured Data Extraction API",
        "docs": "/docs",
    }


@app.post("/extract", response_model=ExtractionResponse)
def extract(request: ExtractionRequest):
    record = extract_record(request.text)
    return ExtractionResponse(extracted_record=record)