from qdrant_client import QdrantClient
import uuid

client = QdrantClient(":memory:")

COLLECTION = "semantic_cache"

client.recreate_collection(
    collection_name=COLLECTION,
    vector_size=384,
    distance="Cosine"
)

def semantic_cache_lookup(embedding, threshold=0.88):
    hits = client.search(
        collection_name=COLLECTION,
        query_vector=embedding,
        limit=1
    )

    if hits and hits[0].score > threshold:
        return hits[0].payload["response"]

    return None


def semantic_cache_store(query, embedding, response):
    client.upsert(
        collection_name=COLLECTION,
        points=[{
            "id": str(uuid.uuid4()),
            "vector": embedding,
            "payload": {
                "query": query,
                "response": response
            }
        }]
    )
