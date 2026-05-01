from fastapi import FastAPI
from src.db import articles

app = FastAPI()

@app.get("/news")
async def get_news():
    data = []
    async for doc in articles.find().limit(20):
        doc["_id"] = str(doc["_id"])
        data.append(doc)
    return data