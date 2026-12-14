
from fastapi import FastAPI

from app.config import APP_NAME, APP_VERSION

from app.api.routes import health, uploads, costs


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=(
        "Cloud billing ingestion and cost analysis API "
        "for SpendSentry AI."
    )
)


# Register API routes

app.include_router(health.router)

app.include_router(uploads.router)

app.include_router(costs.router)


@app.get("/")
def root():

    return {
        "application": APP_NAME,
        "version": APP_VERSION,
        "message": "Welcome to SpendSentry AI API."
    }
