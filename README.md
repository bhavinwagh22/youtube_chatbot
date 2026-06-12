# 🎥 YouTube RAG Chatbot

Chat with any YouTube video using AI.

This project extracts a video's transcript, converts it into embeddings using Sentence Transformers, stores them in a FAISS vector database, and allows users to ask questions about the video using a Groq-powered LLM.

---

## 🚀 Features

- Paste any YouTube URL
- Automatic transcript extraction
- Vector database using FAISS
- Retrieval-Augmented Generation (RAG)
- Chat with video content
- Persistent storage for processed videos
- Streamlit web interface
- Summary generation
- MCQ generation

---

## 🛠 Tech Stack

- Python
- Streamlit
- LangChain
- Groq API
- FAISS
- Sentence Transformers
- YouTube Transcript API

---

## 📂 Project Structure

```text
project/
│
├── app.py
├── rag_backend.py
├── gen.ipynb
├── requirements.txt
├── .gitignore
├── .env
│
└── db/
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/youtube-rag-chatbot.git

cd youtube-rag-chatbot
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Get your API key from:

https://console.groq.com

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Application will start on:

```text
http://localhost:8501
```

---

## 🧠 How It Works

1. User enters a YouTube URL.
2. Transcript is extracted using YouTube Transcript API.
3. Transcript is split into chunks.
4. Chunks are converted into embeddings.
5. Embeddings are stored in a FAISS vector database.
6. Relevant chunks are retrieved based on user queries.
7. Groq LLM generates answers using retrieved context.

---

## 📸 Screenshots

Add screenshots here.

---

## 🔮 Future Improvements

- Multi-video chat
- PDF support
- Notes generation
- Quiz generation
- Multi-language support
- Video timestamp references

---

## 👨‍💻 Author

Bhavin Wagh

GitHub:
https://github.com/bhavinwagh22
