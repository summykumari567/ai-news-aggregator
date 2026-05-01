import feedparser
from src.db import articles
from src.ai_utils import summarize_async, extract_entities_async, embed_async
from src.dedup import is_duplicate

async def ingest_feed(url):
    feed = feedparser.parse(url)

    for i, entry in enumerate(feed.entries):

        exists = await articles.find_one({"url": entry.link})
        if exists:
            continue

        if is_duplicate(entry.summary, i):
            continue

        summary = await summarize_async(entry.summary)
        entities = await extract_entities_async(entry.summary)
        embedding = await embed_async(entry.summary)

        await articles.insert_one({
            "url": entry.link,
            "title": entry.title,
            "summary": summary,
            "entities": entities,
            "embedding": embedding
        })