from .logging import *
import logging
logger = logging.getLogger(__name__)
logger.info("Starting application")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(
    title="FastAPI React App",
    version="0.1.0",
    description="FastAPI + React template project",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/ping", tags=["Healthcheck"])
async def ping():
    return "pong"
