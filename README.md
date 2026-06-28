# 🩺 Medical RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built using **LangChain**, **Google Gemini**, **FAISS**, **HuggingFace Embeddings**, and **Flask**.

The chatbot answers medical questions using information retrieved from a medical textbook instead of relying only on the language model's internal knowledge.

---

## 🚀 Features

- Medical Question Answering
- Retrieval-Augmented Generation (RAG)
- Semantic Search with FAISS
- Google Gemini 2.5 Flash
- HuggingFace Sentence Transformers
- Source Page Citations
- Responsive Chat Interface
- Flask REST API

---

## 🛠 Tech Stack

- Python
- Flask
- LangChain (LCEL)
- Google Gemini 2.5 Flash
- HuggingFace Embeddings
- FAISS
- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

```text
Medical-Chatbot/
│
├── data/
├── faiss_index/
├── static/
├── templates/
│
├── app.py
├── helper.py
├── rag_chain.py
├── prompt.py
├── llm.py
├── config.py
├── create_vector_store.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <your-repository-url>
cd Medical-Chatbot
```

### Create Virtual Environment

```bash
python -m venv myenv
```

### Activate Environment

Windows

```bash
myenv\Scripts\activate
```

Linux / macOS

```bash
source myenv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create `.env`

```
GOOGLE_API_KEY=YOUR_API_KEY
```

### Create FAISS Index

```bash
python create_vector_store.py
```

### Run Application

```bash
python app.py
```

---

## 📸 Demo

## Screenshots

### Home Page

![Home](screenshots/home.png)

### Demo

![Demo](screenshots/demo.png)

### Example Question

```
What is diabetes?
```

### Example Response

```
Diabetes mellitus is a metabolic disease caused by a deficiency of insulin...
```

### Source

```
Page 281
Page 543
Page 635
```

---

## 🔄 RAG Pipeline

```
User Question
      │
      ▼
Flask API
      │
      ▼
FAISS Retriever
      │
      ▼
Relevant Chunks
      │
      ▼
Prompt
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Answer + Source Pages
```

---

## 📌 Future Improvements

- Conversational Memory
- History-aware Retrieval
- Pinecone Vector Database
- User Authentication
- Docker Deployment

---

## 👨‍💻 Author

**Praveen Shakya**

Built as part of my GenAI Engineering learning journey.