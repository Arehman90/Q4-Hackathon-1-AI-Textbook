import os
import requests
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import cohere
from qdrant_client import QdrantClient, models
# from openai_agents import openai_client_sdk # This is incorrect as per spec, should be direct openai usage

# Load environment variables from .env file
load_dotenv()

# --- FastAPI App Init ---
app = FastAPI()

# --- CORS Settings (Critical for Docusaurus) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Security ke liye production mein isay restrict karein, hackathon ke liye "*" okay hai
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Qdrant Connection ---
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_COLLECTION_NAME = "ai_textbook_rag"
QDRANT_EMBEDDING_DIM = 1024 # Cohere embed-english-v3.0 has 1024 dimensions

if not QDRANT_URL or not QDRANT_API_KEY:
    raise ValueError("QDRANT_URL and QDRANT_API_KEY environment variables must be set.")

qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# --- Cohere Embedding Model ---
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
if not COHERE_API_KEY:
    raise ValueError("COHERE_API_KEY environment variable must be set.")
cohere_client = cohere.Client(COHERE_API_KEY)

# --- Gemini LLM Setup (via OpenAI API compatibility) ---
# Use openai-agents-sdk with Gemini 1.5 Flash - this implies using openai library
# configured to a Gemini endpoint.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

if not GEMINI_API_KEY:
    print("WARNING: GEMINI_API_KEY not set. LLM responses will be placeholders.")
    gemini_llm_client = None
else:
    # This needs to be configured to use Gemini 1.5 Flash
    # The spec mentions openai-agents-sdk, but the openai library itself
    # can be configured to use compatible API endpoints.
    # We will use the standard `openai` client configured to the Gemini endpoint.
    from openai import OpenAI
    gemini_llm_client = OpenAI(
        api_key=GEMINI_API_KEY,
        base_url=GEMINI_BASE_URL,
    )

# Request Model for Chat Endpoint
class ChatRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"status": "RAG Chatbot Backend is running."}

@app.post("/chat")
async def chat_with_book(request: ChatRequest):
    try:
        # T015: Embed the user's question using the Cohere model.
        # This will be done here.
        query_embedding = cohere_client.embed(
            texts=[request.question],
            model="embed-english-v3.0",
            input_type="search_query"
        ).embeddings[0]

        # T016: Query the Qdrant database to retrieve relevant context.
        search_result = qdrant_client.query(
            collection_name=QDRANT_COLLECTION_NAME,
            query_vector=query_embedding,
            limit=3, # Retrieve top 3 relevant chunks
            with_payload=True,
        )
        
        context_chunks = [hit.payload["text"] for hit in search_result]
        
        if not context_chunks:
            return {"answer": "I cannot find relevant information in the book for your question."}

        context = "\n\n".join(context_chunks)

        # T017: Construct a prompt for the Gemini 1.5 Flash model.
        llm_prompt_messages = [
            {"role": "system", "content": "You are a helpful assistant that answers questions based ONLY on the provided context from the book. If the answer is not in the context, state that you cannot answer based on the provided information. Be concise and precise."},
            {"role": "user", "content": f"Context: {context}\n\nQuestion: {request.question}\n\nAnswer:"}
        ]

        # T018: Use the openai-agents-sdk to get a response from the Gemini 1.5 Flash model.
        # This means using the OpenAI client configured for Gemini.
        if gemini_llm_client:
            llm_response_obj = gemini_llm_client.chat.completions.create(
                model="gemini-1.5-flash-latest", # Or appropriate Gemini model name
                messages=llm_prompt_messages,
                temperature=0.7,
                max_tokens=250,
            )
            response_text = llm_response_obj.choices[0].message.content
        else:
            response_text = "ERROR: Gemini API Key not set. Cannot generate LLM response."

        # T019: Return the response to the frontend.
        return {"answer": response_text}

    except Exception as e:
        print(f"Backend Error: {e}")
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {e}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8001)