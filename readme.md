# 🛍️ Fashion Store AI Chatbot (RAG using LangChain + ChromaDB + Gradio)

## 📌 Project Overview

This project builds an **AI-powered Fashion Store Assistant Chatbot** using **Retrieval-Augmented Generation (RAG)**. The chatbot behaves like a **real retail store assistant** and answers customer queries using product catalog data stored in a CSV file.

The assistant understands queries such as:

* Show western dresses under ₹1000
* Available jewellery brands?
* Suggest watches with discount
* Do you have Only brand dresses?
* Show footwear options for women

It retrieves relevant product information from a vector database and generates **human-like conversational responses**.

---

# 🚀 Tech Stack

| Component        | Tool                                   |
| ---------------- | -------------------------------------- |
| LLM Framework    | LangChain                              |
| Vector Database  | ChromaDB                               |
| Embeddings Model | sentence-transformers/all-MiniLM-L6-v2 |
| UI               | Gradio ChatInterface                   |
| Dataset          | CSV Product Catalog                    |
| Language         | Python                                 |

---

# 📂 Project Structure

```
Fashion-RAG-Chatbot/
│
├── data/
│   └── fashion_products.csv
│
├── vector_db/
│   └── (Chroma persistent storage)
│
├── document_builder.py
├── rag_pipeline.py
├── app.py
├── requirements.txt
└── README.md
```

---

# 📊 Dataset Structure

# dataset link: https://www.kaggle.com/datasets/mukuldeshantri/ecommerce-fashion-dataset

CSV file columns:

| Column    | Description         |
| --------- | ------------------- |
| BrandName | Product brand       |
| Details   | Product description |
| Sizes     | Available sizes     |
| MRP       | Original price      |
| SellPrice | Discounted price    |
| Discount  | Discount percentage |
| Category  | Product category    |

Hierarchy used:

```
Category
   └── Brand
         └── Products
               └── price
               └── discount
               └── sizes
               └── description
```

---

# 🧠 RAG Architecture Workflow

```
User Question
      ↓
Retriever (ChromaDB)
      ↓
Top-K Relevant Documents
      ↓
Context Injection into LLM
      ↓
Human-style Conversational Response
```

---

# ⚙️ Installation Guide

### Step 1

```
git clone https://github.com/your-username/fashion-rag-chatbot.git
cd fashion-rag-chatbot
```

### Step 2

```
conda create -n fashionbot python=3.10
conda activate fashionbot
```

### Step 3

```
pip install -r requirements.txt
```

# 📄 Vector Database Creation

```
Documents
   ↓
Embeddings (MiniLM)
   ↓
ChromaDB Storage
```

Advantages:

* Persistent storage
* Fast retrieval
* Metadata filtering support
* Production-ready

---

# 📄 Retriever Setup

```
retriever = vectorstore.as_retriever(search_kwargs={"k":6})
```

Returns top 6 relevant documents.

---

# 💬 Gradio Chatbot Interface

Run:

```
python app.py
```

Features:

* ChatGPT-style UI
* Input at bottom
* Conversation memory
* Context-aware responses
* Human-like assistant behaviour

Example:

```
User → Show western dresses
Bot → Available brands include Life, Only, and Fratini starting from ₹599.
```

---

# 🧪 Example Queries

```
Show watches under 2000
Available jewellery brands?
Suggest western dresses with discount
Do you have Only brand dresses?
Show footwear options
```

---

# 🌍 Deployment Options

| Platform           | Supported |
| ------------------ | --------- |
| Local machine      | ✅         |
| HuggingFace Spaces | ✅         |
| Docker             | ✅         |
| AWS EC2            | ✅         |
| Streamlit Cloud    | ✅         |

---

# 📈 Future Improvements

* Hybrid search
* Voice assistant
* WhatsApp chatbot
* FastAPI deployment
* Multi-language support
* Cloud vector database

---

# 🎯 Project Outcome

This project demonstrates:

✅ Industry-level RAG pipeline
✅ Retail recommendation chatbot
✅ ChromaDB vector search system
✅ Conversational AI assistant
✅ End-to-end LangChain application

Portfolio-ready for AI/ML Engineer roles.

---

# 👩‍💻 Author

Jyoti Kumari
AI / ML Engineer Project – Retrieval Augmented Generation Chatbot
