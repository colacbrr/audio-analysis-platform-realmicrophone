"""Main FastAPI application"""

from context.lifespan import lifespan
from config.settings import ALLOWED_ORIGINS, API_TITLE, API_VERSION
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from middleware.logging import log_requests
from routes import api_router, websocket_router

app = FastAPI(
    title=API_TITLE,
    version=API_VERSION,
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials="*" not in ALLOWED_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request logging middleware
app.middleware("http")(log_requests)

# Include routers
app.include_router(api_router, prefix="/api", tags=["api"])
app.include_router(websocket_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
