from fastapi import FastAPI
from router import route_query
from cache import semantic_cache_lookup, semantic_cache_store
from embedder import embed

app = FastAPI()

@app.post("/v1/query")
async def query(payload: dict):
    query = payload["query"]

    embedding = embed(query)

    cached = semantic_cache_lookup(embedding)
    if cached:
        return {
            "response": cached,
            "source": "semantic_cache"
        }

    response, source = route_query(query)

    semantic_cache_store(query, embedding, response)

    return {
        "response": response,
        "source": source
    }