import os
import sys
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

load_dotenv()

def ingest_data():
    if "GOOGLE_API_KEY" not in os.environ:
        print("Error: GOOGLE_API_KEY not found in environment variables. Please set it in .env or export it.")
        sys.exit(1)

    print("Loading data...")
    # 1. Load
    try:
        loader = TextLoader("./product_info.txt")
        documents = loader.load()
        print(f"Loaded {len(documents)} document(s).")
    except Exception as e:
        print(f"Error loading file: {e}")
        return

    # 2. Split
    print("Splitting text...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    splits = text_splitter.split_documents(documents)
    print(f"Split into {len(splits)} chunks.")

    # 3. Embed & Store
    print("Creating embeddings and storing in ChromaDB...")
    try:
        vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=GoogleGenerativeAIEmbeddings(model="models/embedding-001"),
            persist_directory="./chroma_db"
        )
        print("Ingestion complete. Vector store saved to ./chroma_db")
    except Exception as e:
        print(f"Error creating vector store: {e}")

if __name__ == "__main__":
    ingest_data()
