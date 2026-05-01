from openai import OpenAI

client = OpenAI()

async def summarize_async(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Summarize in 2 sentences:\n{text}"}]
    )
    return response.choices[0].message.content

async def extract_entities_async(text):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Extract entities (people, orgs, places):\n{text}"}]
    )
    return response.choices[0].message.content

async def embed_async(text):
    emb = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return emb.data[0].embedding