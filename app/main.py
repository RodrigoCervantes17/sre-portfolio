from fastapi import FastAPI

app = FastAPI(title="sre-portfolio")


@app.get("/health")
def health():
    """Liveness: the process is up and answering."""
    return {"status": "ok"}


@app.get("/ready")
def ready():
    """Readiness: the app can take traffic (later: check DB, etc.)."""
    return {"status": "ready"}
