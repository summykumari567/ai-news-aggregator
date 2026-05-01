import asyncio
from src.ingest import ingest_feed

RSS_FEEDS = [
    "https://feeds.bbci.co.uk/news/rss.xml",
    "https://rss.cnn.com/rss/edition.rss"
]

async def run():
    tasks = [ingest_feed(url) for url in RSS_FEEDS]
    await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(run())