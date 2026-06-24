# 🤖 SmartDoc AI – Ask Your Documents

An AI-powered document Q&A application built with RAG (Retrieval-Augmented Generation).

## 🚀 What it does
Upload any PDF document and ask questions about it in natural language.
The AI finds relevant sections and answers based on actual document content.

## 🛠 Tech Stack
- **Backend:** FastAPI (Python)
- **AI Framework:** LangChain
- **Embeddings:** OpenAI text-embedding-ada-002
- **Vector Database:** Pinecone
- **Frontend:** React.js
- **HTTP Client:** Axios

## 🏗 Architecture
User uploads PDF → Text extracted → Split into chunks →
Converted to embeddings → Stored in Pinecone → User asks question → Similar chunks retrieved → 
GPT answers based on context