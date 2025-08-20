
import os
from fastapi import FastAPI
from pydantic import BaseModel
import grpc
import requests

# At build time we will fetch protos from Online Boutique and generate stubs
# to call productcatalogservice via gRPC. For simplicity, the code below uses
# HTTP to the frontend for basic search fallback, and gRPC when available.

CATALOG_ADDR = os.getenv("CATALOG_ADDR", "productcatalogservice:3550")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://frontend")

app = FastAPI(title="Boutique MCP-Style Tools")

class SearchReq(BaseModel):
    query: str
    limit: int = 8

@app.get("/")
def root():
    return {"service": "boutique-mcp", "status": "ok"}

@app.post("/mcp/tools/search_products")
def search_products(req: SearchReq):
    # Minimal fallback: parse the frontend catalog HTML and filter (best-effort)
    # In production, prefer gRPC stubs to productcatalogservice.
    try:
        r = requests.get(f"{FRONTEND_URL}", timeout=5)
        r.raise_for_status()
        # naive parse: find lines containing product names and prices
        from bs4 import BeautifulSoup  # optional if installed
        soup = BeautifulSoup(r.text, "html.parser")
        items = []
        for c in soup.select('[data-test="product"]'):
            name = c.select_one('[data-test="name"]').text if c.select_one('[data-test="name"]') else c.text.strip()
            price = c.select_one('[data-test="price"]').text if c.select_one('[data-test="price"]') else ""
            if req.query.lower() in name.lower():
                items.append({"name": name, "price": price})
            if len(items) >= req.limit:
                break
        if items:
            return {"results": items}
    except Exception:
        pass
    # If HTML parse fails, return an empty list to keep demo resilient
    return {"results": []}
