from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response
from fastapi import FastAPI
from src.log_analyzer import run_analysis
from fastapi import HTTPException

app = FastAPI(
    title="Production AI Incident Analyzer",
    description="AI-powered production incident monitoring and analysis",
    version="1.0.0"
)
API_REQUESTS = Counter(
    "api_requests_total",
    "Total number of API requests",
    ["endpoint", "method", "status"]
)
@app.middleware("http")
async def track_api_requests(request, call_next):

    response = await call_next(request)

    if request.url.path != "/metrics":
        API_REQUESTS.labels(
            endpoint=request.url.path,
            method=request.method,
            status=str(response.status_code)
        ).inc()

    return response
@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )

@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "Production AI Incident Analyzer",
        "message": "API is running successfully"
    }
@app.post("/analyze")
def analyze_incidents() -> dict:

    try:
        result = run_analysis()

        if result.get("status") == "error":
            raise HTTPException(status_code=404, detail=result["message"])

        return result

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
