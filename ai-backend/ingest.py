import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
import requests
import os
from dotenv import load_dotenv
from qdrant_client import QdrantClient, models
import cohere
import uuid # New import for UUID generation

# Load environment variables from .env file
load_dotenv()

# --- Qdrant Connection ---
def get_qdrant_client():
    qdrant_url = os.getenv("QDRANT_URL")
    qdrant_api_key = os.getenv("QDRANT_API_KEY")

    if not qdrant_url or not qdrant_api_key:
        raise ValueError("QDRANT_URL and QDRANT_API_KEY environment variables must be set.")
    
    client = QdrantClient(
        url=qdrant_url,
        api_key=qdrant_api_key,
    )
    return client

# --- Cohere Embedding Model ---
def get_cohere_client():
    cohere_api_key = os.getenv("COHERE_API_KEY")
    if not cohere_api_key:
        raise ValueError("COHERE_API_KEY environment variable must be set.")
    return cohere.Client(cohere_api_key)

def generate_embeddings(texts, cohere_client):
    """
    Generates embeddings for a list of text chunks using Cohere.
    """
    if not texts:
        return []
    
    response = cohere_client.embed(
        texts=texts,
        model="embed-english-v3.0",
        input_type="clustering" # or "search_document" or "search_query"
    )
    return response.embeddings

def get_urls_from_sitemap(sitemap_url):
    """
    Crawls a sitemap and extracts all URLs.
    """
    try:
        response = requests.get(sitemap_url)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        root = ET.fromstring(response.content)
        urls = [elem.text for elem in root.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        return urls
    except requests.exceptions.RequestException as e:
        print(f"Error fetching sitemap: {e}")
        return []

def scrape_text_from_url(url):
    """
    Scrapes the main text content from a given URL.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # This is a heuristic to get the main content. It might need to be adjusted
        # based on the specific structure of the Docusaurus site.
        main_content = soup.find('main') or soup.find('article') or soup.find('body')
        
        if main_content:
            # Remove script and style elements
            for script_or_style in main_content(['script', 'style']):
                script_or_style.decompose()
            
            text = main_content.get_text(separator=' ', strip=True)
            return text
        return ""
    except requests.exceptions.RequestException as e:
        print(f"Error scraping {url}: {e}")
        return ""

if __name__ == '__main__':
    # Configuration
    SITEMAP_URL = "https://q4hackathon1aitextbook.vercel.app/sitemap.xml"
    COLLECTION_NAME = "ai_textbook_rag"
    EMBEDDING_DIM = 1024  # Cohere embed-english-v3.0 has 1024 dimensions
    DOCUSAURUS_PLACEHOLDER_URL = "https://your-docusaurus-site.example.com"
    ACTUAL_DOCUSAURUS_URL = "https://q4hackathon1aitextbook.vercel.app" # The actual URL where the book is deployed

    # Initialize clients
    qdrant_client = get_qdrant_client()
    cohere_client = get_cohere_client()

    # Get URLs from sitemap
    urls = get_urls_from_sitemap(SITEMAP_URL)
    if not urls:
        print("No URLs found in sitemap. Exiting.")
        exit()

    print(f"Found {len(urls)} URLs in the sitemap. Starting ingestion...")

    # Create Qdrant collection if it doesn't exist
    try:
        qdrant_client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=models.VectorParams(size=EMBEDDING_DIM, distance=models.Distance.COSINE),
        )
        print(f"Collection '{COLLECTION_NAME}' recreated.")
    except Exception as e:
        print(f"Failed to recreate collection (it might already exist): {e}")
        # Try to just get the collection if recreation failed
        qdrant_client.get_collection(collection_name=COLLECTION_NAME)
        print(f"Collection '{COLLECTION_NAME}' already exists or accessed.")


    points = []
    for i, url in enumerate(urls):
        # Replace the placeholder URL with the actual one for scraping
        actual_url_to_scrape = url.replace(DOCUSAURUS_PLACEHOLDER_URL, ACTUAL_DOCUSAURUS_URL)
        print(f"Processing URL {i+1}/{len(urls)}: {actual_url_to_scrape}")
        text_content = scrape_text_from_url(actual_url_to_scrape)
        
        if text_content:
            # Simple chunking for now (can be improved)
            # For hackathon, assuming text is not excessively long per page
            chunk_size = 500
            chunks = [text_content[j:j+chunk_size] for j in range(0, len(text_content), chunk_size)]
            
            # Generate embeddings for chunks
            embeddings = generate_embeddings(chunks, cohere_client)
            
            # Prepare points for Qdrant
            for j, embedding in enumerate(embeddings):
                points.append(
                    models.PointStruct(
                        id=str(uuid.uuid4()), # Generate UUID for each point
                        vector=embedding,
                        payload={"url": actual_url_to_scrape, "text": chunks[j]}
                    )
                )
        else:
            print(f"  -> No text content scraped from {actual_url_to_scrape}.")

    if points:
        print(f"Uploading {len(points)} points to Qdrant...")
        qdrant_client.upsert(
            collection_name=COLLECTION_NAME,
            wait=True,
            points=points
        )
        print(f"Successfully uploaded {len(points)} points to Qdrant collection '{COLLECTION_NAME}'.")
    else:
        print("No points to upload. Qdrant collection remains empty.")
