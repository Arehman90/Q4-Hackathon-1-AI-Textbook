import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import chromadb
import uvicorn
import openai # New import for OpenAI

# App Init
app = FastAPI()

# --- CORS Settings (Critical for Docusaurus) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Security ke liye production mein isay restrict karein, hackathon ke liye "*" okay hai
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Database Connection ---
# Make sure path wahi ho jo tumhare screenshot mein 'chroma_db' folder ka hai
DB_PATH = "./chroma_db"
client = chromadb.PersistentClient(path=DB_PATH)

# Model Load Karna
model = SentenceTransformer("all-MiniLM-L6-v2")

# OpenAI Client (will read API key from OPENAI_API_KEY env var)
# Initialize OpenAI client only if API key is present
if os.getenv("OPENAI_API_KEY"):
    openai_client = openai.OpenAI()
else:
    openai_client = None
    print("WARNING: OPENAI_API_KEY not set. LLM responses will be placeholders.")

# Request Model
class Query(BaseModel):
    question: str

@app.get("/")
def home():
    return {"status": "Backend is running"}

@app.post("/chat")
def ask_question(query: Query):
    try:
        # Collection check karo
        try:
            collection = client.get_collection(name="book_collection")
        except:
            return {"answer": "Error: Database (Collection) nahi mili. Pehle data ingest karo."}

        # Question ko Embed karo
        q_embedding = model.encode(query.question).tolist()
        
        # Search in DB
        results = collection.query(
            query_embeddings=[q_embedding],
            n_results=2 # Top 2 results layenge
        )
        
        if results and results["documents"] and results["documents"][0]:
            context = " ".join(results["documents"][0])
            
            # Construct prompt for LLM
            llm_prompt = f"""
            You are a helpful assistant that answers questions based on the provided text only.
            If the answer is not in the text, respond with "I cannot answer this question based on the provided information."

            Context:
            {context}

            Question: {query.question}

            Answer:
            """
            
            if os.getenv("OPENAI_API_KEY"):
                llm_response_obj = openai_client.chat.completions.create(
                    model="gpt-3.5-turbo", # Ya koi aur model jo tum use kar rahe ho
                    messages=[{"role": "user", "content": llm_prompt}],
                    temperature=0.7 # Creativity ke liye
                )
                llm_response = llm_response_obj.choices[0].message.content
            else:
                llm_response = "LLM_API_KEY not set. Cannot generate response. Context:\n" + context

            return {"answer": llm_response}
        
        return {"answer": "Sorry, is sawal ka jawab book mein nahi mila."}

    except Exception as e:
        print(f"Error: {e}")
        return {"answer": "Something went wrong in the backend."}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)  # <-- Change here