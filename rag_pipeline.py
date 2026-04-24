from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import os
from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI
from document_builder import langchain_docs

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def vector_db():
    db_name = "vector_db"
    documents = langchain_docs()
    if os.path.exists(db_name):
        print("Loading existing vector database...")
        vectorstore = Chroma(persist_directory=db_name,embedding_function=embedding_model)
    else:
        print("Creating new vector database...")
        vectorstore = Chroma.from_documents(documents=documents,embedding=embedding_model,persist_directory=db_name)
        vectorstore.persist()
  
    return vectorstore

if __name__ == "__main__":
    print(f'Vectorstore created with {vector_db()._collection.count()} documents')  
