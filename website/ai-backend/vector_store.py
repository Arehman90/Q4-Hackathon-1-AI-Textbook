import os
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

BOOK_PATH = "../docs"
DB_PATH = "./chroma_db"  # Path ko explicit kar diya

# CHANGE 1: PersistentClient use karein taaki data disk par save ho
client = chromadb.PersistentClient(path=DB_PATH)

# CHANGE 2: Collection ka naam "book_collection" rakha (API file se match karne ke liye)
collection = client.get_or_create_collection(name="book_collection")

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_markdown_files():
    text = ""
    if not os.path.exists(BOOK_PATH):
        print(f"Error: Directory '{BOOK_PATH}' not found.")
        return ""
        
    for root, _, files in os.walk(BOOK_PATH):
        for file in files:
            if file.endswith(".md"):
                with open(os.path.join(root, file), "r", encoding="utf-8") as f:
                    text += f.read() + "\n"
    return text

def create_chunks(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    return splitter.split_text(text)

if __name__ == "__main__":
    text = load_markdown_files()
    if text:
        chunks = create_chunks(text)

        embeddings = model.encode(chunks).tolist()
        ids = [str(i) for i in range(len(chunks))]

        collection.add(
            documents=chunks,
            embeddings=embeddings,
            ids=ids
        )

        print("✅ Chroma Vector DB created at:", DB_PATH)
        print("📦 Total chunks stored:", len(chunks))
    else:
        print("❌ No text found to process.")