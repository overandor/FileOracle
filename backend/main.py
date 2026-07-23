from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class QueryRequest(BaseModel):
    query: str
    # Additional fields can be added as needed, e.g., context, memory

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/query")
async def query_endpoint(request: QueryRequest):
    # Placeholder implementation: echo the query back
    # In production, integrate with FileOracle logic using google-antigravity utilities
    if not request.query:
        raise HTTPException(status_code=400, detail="Query cannot be empty")
    return {"response": f"Echo: {request.query}"}

import os
import json
from .graph import build_graph

# Graph endpoint
@app.get("/graph")
async def get_graph(root: str = None):
    """Return a JSON graph of the filesystem.
    If ``root`` is not provided, scans the current working directory.
    """
    scan_root = root or os.getcwd()
    try:
        graph_data = build_graph(scan_root)
        return graph_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
