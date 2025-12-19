# Tasks: Book-based AI Chatbot

**Input**: Design documents from `specs/5-ai-chatbot/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Setup

**Goal**: Prepare the project structure for the chatbot.

- [x] T001 [US1] Create a new directory `website/static/chatbot/` for the chatbot's frontend files.
- [x] T002 [US1] Create empty files `chatbot.html`, `chatbot.css`, and `chatbot.js` in `website/static/chatbot/`.
- [x] T003 [US1] Update `ai-backend/requirements.txt` to include `fastapi`, `uvicorn`, `chromadb`, `openai`, and `sentence-transformers`.
- [x] T004 [US1] Enable CORS in `ai-backend/api.py` to allow requests from the Docusaurus development server.

---

## Phase 2: Backend Development (API)

**Goal**: Implement the backend logic for the chatbot.

### User Story 1 - Ask a Question (P1)

- [x] T005 [US1] Create a new `/chat` endpoint in `ai-backend/api.py` that accepts a POST request with a user's question.
- [x] T006 [US1] In the `/chat` endpoint, embed the user's question into a vector using a sentence-transformer model.
- [x] T007 [US1] In the `/chat` endpoint, query the ChromaDB vector database to retrieve relevant book content chunks.
- [x] T008 [US1] In the `/chat` endpoint, construct a prompt for the LLM that includes the user's question and the retrieved content.
- [x] T009 [US1] In the `/chat` endpoint, send the prompt to the LLM API and receive the generated response.
- [x] T010 [US1] In the `/chat` endpoint, return the LLM's response to the frontend.

---

## Phase 3: Frontend Development (UI)

**Goal**: Implement the frontend interface for the chatbot.

### User Story 1 - Ask a Question (P1)

- [x] T011 [US1] Create the HTML structure for the chat panel in `website/static/chatbot/chatbot.html`.
- [x] T012 [US1] Style the chat panel using CSS in `website/static/chatbot/chatbot.css`.
- [x] T013 [US1] In `website/static/chatbot/chatbot.js`, write JavaScript to handle user input from the chat panel.
- [x] T014 [US1] In `website/static/chatbot/chatbot.js`, write JavaScript to send a POST request to the `/chat` endpoint with the user's question.
- [x] T015 [US1] In `website/static/chatbot/chatbot.js`, write JavaScript to receive the response from the backend and display it in the chat panel.

### User Story 2 - View Chat History (P2)

- [x] T016 [US2] In `website/static/chatbot/chatbot.js`, implement a simple in-memory array to store the chat history for the current session.
- [x] T017 [US2] In `website/static/chatbot/chatbot.js`, update the chat panel to display the entire chat history after each new message.

---

## Phase 4: Integration and Finalization

**Goal**: Integrate the frontend and backend, and finalize the chatbot feature.

- [x] T018 [US1] Modify `website/docusaurus.config.ts` to inject `chatbot.html`, `chatbot.css`, and `chatbot.js` into every Docusaurus page.
- [x] T019 [US1] Test the end-to-end functionality of the chatbot on a localhost environment.
- [x] T020 [US1] Verify that the chatbot's responses are based only on the book's content.
- [x] T021 [US2] Verify that the chat history is displayed correctly.

**Checkpoint**: Human review of the completed chatbot functionality.

---
## Dependencies & Execution Order

- **Phase 1 (Setup)** must be completed before **Phase 2** and **Phase 3**.
- **Phase 2 (Backend)** and **Phase 3 (Frontend)** can be worked on in parallel.
- **Phase 4 (Integration)** must be completed after both **Phase 2** and **Phase 3** are done.
