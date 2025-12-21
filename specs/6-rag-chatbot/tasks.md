# Tasks: RAG Chatbot

**Input**: Design documents from `specs/6-rag-chatbot/`
**Prerequisites**: plan.md, spec.md

## Phase 1: Setup and Environment Configuration

**Goal**: Prepare the project structure and environment for the chatbot.

- [x] T001 [US1] Create a new directory `ai-backend/` for the chatbot's backend files.
- [x] T002 [US1] Create a `.env` file in `ai-backend/` with placeholders for `GEMINI_API_KEY`, `COHERE_API_KEY`, `QDRANT_URL`, and `QDRANT_API_KEY`.
- [x] T003 [US1] Create `ai-backend/ingest.py` and `ai-backend/api.py`.
- [x] T004 [US1] Update `ai-backend/requirements.txt` with `fastapi`, `uvicorn`, `qdrant-client`, `cohere`, `openai-agents-sdk`, `beautifulsoup4`, `requests`, `python-dotenv`.
- [ ] T005 [US3] (Cancelled - using HTML/CSS/JS directly in website root) Create a new directory `website/src/theme/Chatbot/`.
- [ ] T006 [US3] (Cancelled - using HTML/CSS/JS directly in website root) Create empty files `index.tsx` and `styles.module.css` in `website/src/theme/Chatbot/`.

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

**Goal**: Implement the frontend interface for the chatbot using plain HTML/CSS/JS.

### User Story 3 - Frontend Interaction (P2)

- [ ] T020 [US3] [MANUAL] Create/update `website/chatbot.html`, `website/chatbot.css`, and `website/chatbot.js` with the following content:

    **`website/chatbot.html`:**
    ```html
    <div id="chatbot-container">
        <div id="chatbot-panel" style="display: none;">
            <div id="chat-header">
                <h3>Book Chatbot</h3>
                <button id="close-chat">X</button>
            </div>
            <div id="chat-display">
                <!-- Messages will be dynamically inserted here -->
            </div>
            <div id="chat-input-container">
                <input type="text" id="chat-input" placeholder="Ask a question..." />
                <button id="chat-send">Send</button>
            </div>
        </div>
        <button id="open-chat-button" class="fab">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="feather feather-message-circle"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path></svg>
        </button>
    </div>
    ```

    **`website/chatbot.css`:**
    ```css
    #chatbot-panel {
        position: fixed;
        bottom: 90px;
        right: 20px;
        width: 350px;
        height: 500px;
        background-color: white;
        border: 1px solid #ccc;
        border-radius: 15px; /* More rounded corners */
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        display: flex;
        flex-direction: column;
        font-family: Arial, sans-serif;
        z-index: 1000;
        transition: opacity 0.3s, transform 0.3s;
    }

    #chat-header {
        background-color: #f7f7f7;
        padding: 15px;
        border-bottom: 1px solid #eee;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-top-left-radius: 15px;
        border-top-right-radius: 15px;
    }

    #chat-header h3 {
        margin: 0;
        font-size: 1.1em;
        font-weight: 600;
    }

    #close-chat {
        background: none;
        border: none;
        font-size: 1.5em;
        cursor: pointer;
        color: #999;
    }

    #chat-display {
        flex-grow: 1;
        padding: 15px;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
        background-color: #f9f9f9;
    }

    .chat-message {
        margin-bottom: 12px;
        padding: 10px 15px;
        border-radius: 20px;
        max-width: 85%;
        word-wrap: break-word;
    }

    .user-message {
        align-self: flex-end;
        background-color: #007bff;
        color: white;
        border-bottom-right-radius: 5px;
    }

    .bot-message {
        align-self: flex-start;
        background-color: #e9e9eb;
        color: black;
        border-bottom-left-radius: 5px;
    }

    #chat-input-container {
        display: flex;
        padding: 15px;
        border-top: 1px solid #eee;
        background-color: #f7f7f7;
        border-bottom-left-radius: 15px;
        border-bottom-right-radius: 15px;
    }

    #chat-input {
        flex-grow: 1;
        padding: 10px;
        border: 1px solid #ccc;
        border-radius: 20px;
        margin-right: 10px;
    }

    #chat-send {
        background-color: #007bff;
        color: white;
        border: none;
        padding: 10px 15px;
        border-radius: 20px;
        cursor: pointer;
        font-weight: 600;
    }

    .fab {
        position: fixed;
        bottom: 20px;
        right: 20px;
        width: 60px;
        height: 60px;
        background-color: #007bff;
        color: white;
        border: none;
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        cursor: pointer;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
        z-index: 1000;
        transition: transform 0.2s;
    }

    .fab:hover {
        transform: scale(1.1);
    }
    
    .thinking-message {
        font-style: italic;
    }
    ```

    **`website/chatbot.js`:**
    ```javascript
    document.addEventListener('DOMContentLoaded', async () => {
        const response = await fetch('/chatbot.html');
        const chatbotHtml = await response.text();
        document.body.insertAdjacentHTML('beforeend', chatbotHtml);

        const chatbotPanel = document.getElementById('chatbot-panel');
        const openChatButton = document.getElementById('open-chat-button');
        const closeChatButton = document.getElementById('close-chat');
        const chatInput = document.getElementById('chat-input');
        const chatSendButton = document.getElementById('chat-send');
        const chatDisplay = document.getElementById('chat-display');

        let chatHistory = [{ sender: 'bot', text: 'Hello! Ask me anything about the book.' }];

        const renderChatHistory = () => {
            chatDisplay.innerHTML = '';
            chatHistory.forEach(message => {
                const messageEl = document.createElement('div');
                messageEl.classList.add('chat-message', `${message.sender}-message`);
                const p = document.createElement('p');
                p.textContent = message.text;
                messageEl.appendChild(p);
                chatDisplay.appendChild(messageEl);
            });
            chatDisplay.scrollTop = chatDisplay.scrollHeight;
        };
        
        renderChatHistory();

        openChatButton.addEventListener('click', () => {
            chatbotPanel.style.display = 'flex';
            openChatButton.style.display = 'none';
        });

        closeChatButton.addEventListener('click', () => {
            chatbotPanel.style.display = 'none';
            openChatButton.style.display = 'block';
        });

        const sendMessage = async () => {
            const userMessage = chatInput.value.trim();
            if (!userMessage) return;

            chatHistory.push({ sender: 'user', text: userMessage });
            renderChatHistory();
            chatInput.value = '';

            const thinkingEl = document.createElement('div');
            thinkingEl.classList.add('chat-message', 'bot-message', 'thinking-message');
            const p = document.createElement('p');
            p.textContent = 'Thinking...';
            thinkingEl.appendChild(p);
            chatDisplay.appendChild(thinkingEl);
            chatDisplay.scrollTop = chatDisplay.scrollHeight;

            try {
                const res = await fetch('http://127.0.0.1:8001/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ question: userMessage }),
                });
                const data = await res.json();
                chatHistory.push({ sender: 'bot', text: data.answer });
            } catch (error) {
                console.error('Error:', error);
                chatHistory.push({ sender: 'bot', text: 'Error: Could not connect to the chatbot.' });
            } finally {
                renderChatHistory();
            }
        };

        chatSendButton.addEventListener('click', sendMessage);
        chatInput.addEventListener('keypress', (e) => e.key === 'Enter' && sendMessage());
    });
    ```
- [ ] T021 [US3] (Cancelled - consolidated into T020)
- [ ] T022 [US3] (Cancelled - consolidated into T020)
- [ ] T023 [US3] (Cancelled - consolidated into T020)
- [ ] T024 [US3] (Cancelled - consolidated into T020)
- [ ] T025 [US3] (Cancelled - consolidated into T020)
- [ ] T026 [US3] (Cancelled - consolidated into T020)

---

## Phase 5: Integration and Finalization

**Goal**: Integrate the frontend and backend, and finalize the chatbot feature.

- [ ] T027 [US3] [MANUAL] Modify `website/docusaurus.config.ts` to inject `website/chatbot.css` and `website/chatbot.js` into every Docusaurus page.
- [ ] T028 [US2] Test the end-to-end functionality of the chatbot on a localhost environment.
- [ ] T029 [US2] Verify that the chatbot's responses are based only on the book's content.

**Checkpoint**: Human review of the completed chatbot functionality.
