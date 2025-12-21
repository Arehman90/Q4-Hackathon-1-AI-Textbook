# Feature Specification: RAG Chatbot for AI Textbook

**Feature Branch**: `6-rag-chatbot`
**Created**: 2025-12-11
**Status**: Draft
**Input**: User description: "/sp.specify I want to implement a RAG (Retrieval-Augmented Generation) Chatbot for my AI Textbook project. ### 1. Objective Build a chatbot that can answer user questions based ONLY on the content of my book. It should use a sitemap to extract data, convert it into vectors, and store it in a vector database for retrieval. ### 2. Technical Stack & Credentials - **LLM Agent:** Use `openai-agents-sdk` with Gemini 1.5 Flash. - **Gemini API Key:** AIzaSyC3d0Va8BR8uJU9F6EQMs0VqNNJj0R0JPY - **Base URL:** https://generativelanguage.googleapis.com/v1beta/openai/ - **Embeddings:** Use Cohere model `embed-english-v3.0`. - **Cohere API Key:** lhS5NUeYkJjixXDVvlXy38ArhGJjqtDTKiwZNWxY - **Vector Database:** Qdrant Cloud. - **URL:** https://53a1a869-5895-43f1-a309-f5cadf46fac8.europe-west3-0.gcp.cloud.qdrant.io:6333 - **API Key:** eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.dID6qVtQ4UsiEtrtiNlPB0JZaglcuNOvjYIX448zmhY - **Data Source:** https://q4hackathon1aitextbook.vercel.app/sitemap.xml ### 3. Core Components to Specify - **Ingestion Module:** A script to crawl the sitemap, scrape text, and upload embeddings to Qdrant. - **RAG Backend:** A FastAPI server that uses an agent to retrieve context from Qdrant before answering. - **Frontend UI:** A floating React chatbot component to be embedded in the Docusaurus site. ### 4. Constraints - Strict adherence to the book's context (No hallucinations). - Secure handling of environment variables."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Data Ingestion (Priority: P1)

As a developer, I want a script that can crawl a sitemap, scrape the content from the URLs, and upload the text and their embeddings to a Qdrant vector database, so that the chatbot has the necessary knowledge base.

**Why this priority**: Without the book's content in the vector database, the chatbot cannot function.

**Independent Test**: Can be fully tested by running the ingestion script and verifying that the Qdrant database contains the expected number of vectors and text chunks from the sitemap.

**Acceptance Scenarios**:

1.  **Given** a sitemap URL, **When** I run the ingestion script, **Then** it crawls all the URLs in the sitemap.
2.  **Given** a URL, **When** the script processes it, **Then** it extracts the main text content.
3.  **Given** the extracted text, **When** the script processes it, **Then** it generates embeddings using the Cohere `embed-english-v3.0` model.
4.  **Given** the text chunks and embeddings, **When** the script runs, **Then** it uploads them to the Qdrant Cloud vector database.

---

### User Story 2 - Ask a Question (Priority: P1)

As a reader, I want to ask a question in a chat interface and receive a clear, concise answer based *only* on the book's content, so that I can quickly clarify concepts.

**Why this priority**: This is the core functionality of the chatbot from a user's perspective.

**Independent Test**: Can be fully tested by sending a question to the chatbot's API endpoint and verifying that the response is relevant, accurate, and based on the book's content.

**Acceptance Scenarios**:

1.  **Given** I send a question to the FastAPI backend, **When** it processes the request, **Then** it retrieves relevant context from the Qdrant database.
2.  **Given** the retrieved context and my question, **When** the backend generates a response, **Then** it uses the Gemini 1.5 Flash model via the `openai-agents-sdk`.
3.  **Given** I have received a response, **When** I inspect it, **Then** it is based only on the retrieved book content and does not hallucinate.

---

### User Story 3 - Frontend Interaction (Priority: P2)

As a reader, I want a floating chatbot interface on the Docusaurus site where I can ask questions and see the conversation history, so that I can easily interact with the chatbot on any book page.

**Why this priority**: A user-friendly frontend is necessary for a good user experience, but the backend functionality must be in place first.

**Independent Test**: Can be tested by loading the Docusaurus site and verifying that the chatbot component is present and functional.

**Acceptance Scenarios**:

1.  **Given** I am on any book page, **When** the page loads, **Then** I see a floating chatbot component.
2.  **Given** I type a question in the chatbot and submit it, **When** I receive a response, **Then** the conversation is displayed in the chat history.
3.  **Given** the chatbot is open, **When** I click a "close" button, **Then** the chatbot is minimized.

---

### Edge Cases

-   What if the sitemap is unavailable or malformed? The ingestion script should handle this gracefully with an error message.
-   What if the user asks a question that has no relevant context in the book? The chatbot should respond that it cannot answer based on the provided text.
-   How should API keys and other credentials be handled securely? They should be stored as environment variables, not hardcoded.

## Requirements *(mandatory)*

### Functional Requirements

-   **FR-001**: The system MUST have a data ingestion module to process a sitemap and upload content to Qdrant.
-   **FR-002**: The ingestion module MUST use the Cohere `embed-english-v3.0` model for embeddings.
-   **FR-003**: The RAG backend MUST be a FastAPI server.
-   **FR-004**: The backend MUST use the `openai-agents-sdk` to interact with the Gemini 1.5 Flash model.
-   **FR-005**: The backend MUST retrieve context from a Qdrant Cloud vector database.
-   **FR-006**: The chatbot's responses MUST be strictly based on the retrieved book content.
-   **FR-007**: The frontend MUST be a floating React chatbot component.
-   **FR-008**: The frontend component MUST be embeddable in the Docusaurus site.
-   **FR-009**: All API keys and credentials MUST be handled via environment variables.

### Key Entities *(include if feature involves data)*

-   **Sitemap URL**: The entry point for data ingestion.
-   **Text Chunk**: A segment of scraped text from a book page.
-   **Vector Embedding**: The numerical representation of a text chunk.
-   **Qdrant Point**: A data point in Qdrant, containing a vector embedding and its corresponding text chunk as payload.
-   **Chat Message**: A single message in the chat history, with a sender and content.

## Success Criteria *(mandatory)*

### Measurable Outcomes

-   **SC-001**: The ingestion script successfully processes 100% of the URLs in the sitemap.
-   **SC-002**: 95% of questions about content explicitly in the book receive a relevant and accurate answer.
-   **SC-003**: 100% of chatbot responses are based only on the retrieved book content, with no hallucinations.
-   **SC-004**: The average response time from submitting a question to receiving a response is less than 5 seconds on a localhost environment.
-   **SC-005**: The chatbot UI is successfully rendered on all book pages.
