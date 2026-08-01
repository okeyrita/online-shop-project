import asyncio

from fastapi import FastAPI


app = FastAPI(
    title="Async Shop",
    version="1.0.0",
    docs_url="/api/docs"
)
