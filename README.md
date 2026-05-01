# 📰 Real-Time AI News Aggregator (MongoDB + RSS + LLM)

This project builds a **real-time AI-powered news aggregator** that fetches articles from RSS feeds, removes duplicates, generates summaries, extracts entities, and serves data via an API.

---

## 🚀 Features

* 📡 Fetch news from multiple RSS feeds
* 🔁 Remove duplicate articles (MinHash)
* 🤖 Generate 2-line summaries using LLM
* 🧠 Extract entities (people, orgs, locations)
* 📦 Store data in MongoDB
* 🌐 Expose REST API using FastAPI

---

## 📁 Project Structure

```bash id="v2m8zx"
ai-news-aggregator/
│── src/
│   ├── db.py
│   ├── ingest.py
│   ├── ai_utils.py
│   ├── dedup.py
│   └── api.py
│
│── requirements.txt
│── main.py
│── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash id="p6h2fa"
git clone https://github.com/your-username/ai-news-aggregator.git
cd ai-news-aggregator
```

### 2. Install Dependencies

```bash id="g7z1xy"
pip install -r requirements.txt
```

---

## 🔑 Setup API Key

### Windows

```bash id="k9t2jq"
setx OPENAI_API_KEY "your_api_key"
```

### Mac/Linux

```bash id="r4x8lw"
export OPENAI_API_KEY=your_api_key
```

Restart terminal after setting.

---

## 🗄️ MongoDB Setup

Make sure MongoDB is running locally:

```bash id="y5c1nd"
mongodb://localhost:27017
```

Database used:

```id="h3l7sa"
news_db
```

Collection:

```id="q8v2kp"
articles
```

---

## ▶️ Run Project

### 1. Ingest RSS Feeds

```bash id="t2z8md"
python main.py
```

### 2. Start API Server

```bash id="j7q4lu"
uvicorn src.api:app --reload
```

---

## 🌐 API Endpoint

Open in browser:

```id="d6m1zx"
http://127.0.0.1:8000/news
```

---

## 🔄 Workflow

1. Fetch RSS feeds
2. Check duplicates
3. Generate summary
4. Extract entities
5. Store in MongoDB
6. Serve via API

---

## 📊 Example Output

```json id="e8k3xp"
{
  "title": "Global Market Update",
  "summary": "Markets saw moderate growth today. Tech stocks led gains.",
  "entities": "Apple, Microsoft, USA"
}
```

---

## 🛒 Real Use Case

* Personalized news apps
* Business dashboards
* Content aggregation platforms
* AI-powered recommendation systems

---

## 📌 Future Improvements

* Add user personalization (embeddings)
* Add search with MongoDB text index
* Build frontend (Flutter / React)
* Deploy on cloud (AWS / GCP)

---

## 🤝 Contributing

Pull requests are welcome!

---

## 📄 License

MIT License

---

## 👩‍💻 Author

Summy Kumari
GitHub: https://github.com/summykumari567
