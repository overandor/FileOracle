import os
import json
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .graph import build_graph
from .fileoracle import process_query

app = FastAPI(title="FileOracle", version="1.0.0")

class QueryRequest(BaseModel):
    query: str

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/query")
async def query_endpoint(request: QueryRequest):
    if not request.query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    res = process_query(request.query)
    return res

@app.get("/graph")
async def get_graph(root: str = None):
    scan_root = root or os.getcwd()
    try:
        graph_data = build_graph(scan_root)
        return graph_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Mount frontend static files
frontend_dir = Path(__file__).parent.parent / "frontend"
if frontend_dir.exists():
    app.mount("/", StaticFiles(directory=str(frontend_dir), html=True), name="static")
