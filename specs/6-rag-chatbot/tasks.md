# Tasks: RAG Chatbot

**Input**: Design documents from `specs/6-rag-chatbot/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Setup and Environment Configuration

**Goal**: Prepare the project structure and environment for the chatbot.

- [x] T001 [US1] Create a new directory `ai-backend/` for the chatbot's backend files.
- [x] T002 [US1] Create a `.env` file in `ai-backend/` with placeholders for `GEMINI_API_KEY`, `COHERE_API_KEY`, `QDRANT_URL`, and `QDRANT_API_KEY`.
- [x] T003 [US1] Create `ai-backend/ingest.py` and `ai-backend/api.py`.
- [x] T004 [US1] Update `ai-backend/requirements.txt` with `fastapi`, `uvicorn`, `qdrant-client`, `cohere`, `openai-agents-sdk`, `beautifulsoup4`, `requests`, `python-dotenv`.
- [ ] T005 [US3] (Cancelled - using direct HTML/CSS/JS in website root) Create a new directory `website/src/theme/Chatbot/`.
- [ ] T006 [US3] (Cancelled - using direct HTML/CSS/JS in website root) Create empty files `index.tsx` and `styles.module.css` in `website/src/theme/Chatbot/`.

---

## Phase 2: Data Ingestion

**Goal**: Implement the data ingestion script to populate the Qdrant database.

### User Story 1 - Data Ingestion (P1)

- [x] T007 [US1] In `ai-backend/ingest.py`, write a function to crawl a sitemap and extract all URLs.
- [x] T008 [US1] In `ai-backend/ingest.py`, write a function to scrape the main text content from a given URL using BeautifulSoup.
- [x] T009 [US1] In `ai-backend/ingest.py`, write a function to connect to the Qdrant Cloud database using the environment variables.
- [x] T010 [US1] In `ai-backend/ingest.py`, write a function to generate embeddings for text chunks using the Cohere `embed-english-v3.0` model.
- [x] T011 [US1] In `ai-backend/ingest.py`, write the main script logic to orchestrate crawling, scraping, embedding, and uploading to Qdrant.
- [x] T012 [US1] Test the ingestion script with the provided sitemap URL and verify that the data is in Qdrant.

**Checkpoint**: Human review of the populated Qdrant database.

---

## Phase 3: Backend Development (API)

**Goal**: Implement the backend logic for the chatbot.

### User Story 2 - Ask a Question (P1)

- [x] T013 [US2] In `ai-backend/api.py`, create a FastAPI app and a `/chat` endpoint that accepts a POST request with a user's question.
- [x] T014 [US2] Enable CORS in `ai-backend/api.py`.
- [x] T015 [US2] In the `/chat` endpoint, embed the user's question using the Cohere model.
- [x] T016 [US2] In the `/chat` endpoint, query the Qdrant database to retrieve relevant context.
- [x] T017 [US2] In the `/chat` endpoint, construct a prompt for the Gemini 1.5 Flash model.
- [x] T018 [US2] In the `/chat` endpoint, use the `openai-agents-sdk` to get a response from the Gemini 1.5 Flash model.
- [x] T019 [US2] In the `/chat` endpoint, return the response to the frontend.

**Checkpoint**: Human review of the `/chat` endpoint's functionality using an API testing tool.

---

## Phase 4: Frontend Development (UI)

**Goal**: Implement the frontend interface for the chatbot.

### User Story 3 - Frontend Interaction (P2)

- [x] T020 [US3] In `website/static/chatbot/chatbot.html`, create the HTML structure for the chat panel (same as previous chatbot).
- [x] T021 [US3] In `website/static/chatbot/chatbot.css`, style the chat panel (same as previous chatbot).
- [x] T022 [US3] In `website/static/chatbot/chatbot.js`, write JavaScript to handle user input and send POST requests to the `/chat` endpoint (same as previous chatbot).
- [x] T023 [US3] In `website/static/chatbot/chatbot.js`, display the conversation history (same as previous chatbot).

---

## Phase 5: Integration and Finalization

**Goal**: Integrate the frontend and backend, and finalize the chatbot feature.

- [x] T024 [US3] Modify `website/docusaurus.config.ts` to inject `chatbot.html` (via `customFields`), `chatbot.css` (via `stylesheets`), and `chatbot.js` (via `scripts`) into every Docusaurus page.
- [x] T025 [US2] Test the end-to-end functionality of the chatbot on a localhost environment.
- [x] T026 [US2] Verify that the chatbot's responses are based only on the book's content.

**Checkpoint**: Human review of the completed chatbot functionality.

---
## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed before **Phase 2**, **Phase 3**, and **Phase 4**.
- **Phase 2 (Data Ingestion)** must be completed before **Phase 3 (Backend)** can be fully tested.
- **Phase 3 (Backend)** and **Phase 4 (Frontend)** can be worked on in parallel.
- **Phase 5 (Integration)** must be completed after both **Phase 3** and **Phase 4** are done.
