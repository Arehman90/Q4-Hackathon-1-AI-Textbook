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

- [ ] T020 [US3] [MANUAL] Create `website/chatbot.html` with the following HTML structure. Save it to `website/chatbot.html`.

    ```html
    <div id="chatbot-panel" style="display: none;">
        <div id="chat-header">
            <h3>Book Chatbot</h3>
            <button id="close-chat">X</button>
        </div>
        <div id="chat-display">
            <div class="chat-message bot-message">
                <p>Hello! Ask me anything about the book.</p>
            </div>
        </div>
        <div id="chat-input-container">
            <input type="text" id="chat-input" placeholder="Ask a question..." />
            <button id="chat-send">Send</button>
        </div>
    </div>
    <button id="open-chat-button">Open Chat</button>
    ```

- [ ] T021 [US3] [MANUAL] Create `website/chatbot.css` to style the chat panel with the following CSS. Save it to `website/chatbot.css`.

    ```css
    #chatbot-panel {
        position: fixed;
        bottom: 20px;
        right: 20px;
        width: 350px;
        height: 500px;
        background-color: white;
        border: 1px solid #ccc;
        border-radius: 10px;
        box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        display: flex;
        flex-direction: column;
        font-family: Arial, sans-serif;
        z-index: 1000;
    }

    #chat-header {
        background-color: #f0f0f0;
        padding: 10px;
        border-bottom: 1px solid #ccc;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    #chat-header h3 {
        margin: 0;
        font-size: 1.2em;
    }

    #close-chat {
        background: none;
        border: none;
        font-size: 1.2em;
        cursor: pointer;
    }

    #chat-display {
        flex-grow: 1;
        padding: 10px;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
    }

    .chat-message {
        margin-bottom: 10px;
        padding: 8px 12px;
        border-radius: 15px;
        max-width: 80%;
    }

    .user-message {
        align-self: flex-end;
        background-color: #007bff;
        color: white;
        border-bottom-right-radius: 2px;
    }

    .bot-message {
        align-self: flex-start;
        background-color: #e2e2e2;
        color: black;
        border-bottom-left-radius: 2px;
    }

    #chat-input-container {
        display: flex;
        padding: 10px;
        border-top: 1px solid #ccc;
    }

    #chat-input {
        flex-grow: 1;
        padding: 8px;
        border: 1px solid #ccc;
        border-radius: 5px;
        margin-right: 10px;
    }

    #chat-send {
        background-color: #007bff;
        color: white;
        border: none;
        padding: 8px 15px;
        border-radius: 5px;
        cursor: pointer;
    }

    #open-chat-button {
        position: fixed;
        bottom: 20px;
        right: 20px;
        background-color: #007bff;
        color: white;
        border: none;
        padding: 15px 20px;
        border-radius: 30px;
        cursor: pointer;
        box-shadow: 0 0 10px rgba(0, 0, 0, 0.2);
        z-index: 1000;
    }

    .chat-message.thinking-message {
        align-self: flex-start;
        background-color: #d1ecf1; /* Light blue for thinking state */
        color: #0c5460;
        font-style: italic;
        border-bottom-left-radius: 2px;
    }
    ```

- [ ] T022 [US3] [MANUAL] Create `website/chatbot.js` with the following JavaScript. Save it to `website/chatbot.js`.

    ```javascript
    document.addEventListener('DOMContentLoaded', async () => {
        // Dynamically load chatbot.html content
        const response = await fetch('/chatbot.html'); // Path is relative to baseUrl
        const chatbotHtml = await response.text();
        document.body.insertAdjacentHTML('beforeend', chatbotHtml);

        const chatbotPanel = document.getElementById('chatbot-panel');
        const openChatButton = document.getElementById('open-chat-button');
        const closeChatButton = document.getElementById('close-chat');
        const chatInput = document.getElementById('chat-input');
        const chatSendButton = document.getElementById('chat-send');
        const chatDisplay = document.getElementById('chat-display');

        let chatHistory = []; // New: In-memory chat history

        // Function to render chat history
        const renderChatHistory = () => {
            chatDisplay.innerHTML = ''; // Clear current display
            chatHistory.forEach(message => {
                chatDisplay.innerHTML += `<div class="chat-message ${message.sender}-message"><p>${message.text}</p></div>`;
            });
            chatDisplay.scrollTop = chatDisplay.scrollHeight;
        };

        // New: Initial bot message to add to history
        chatHistory.push({ sender: 'bot', text: 'Hello! Ask me anything about the book.' });
        renderChatHistory();

        // Function to toggle chat panel visibility
        openChatButton.addEventListener('click', () => {
            chatbotPanel.style.display = 'flex';
            openChatButton.style.display = 'none';
            renderChatHistory(); // Render history when opening
        });

        closeChatButton.addEventListener('click', () => {
            chatbotPanel.style.display = 'none';
            openChatButton.style.display = 'block';
        });

        // Function to send message
        const sendMessage = () => {
            const userMessage = chatInput.value.trim();
            if (userMessage) {
                chatHistory.push({ sender: 'user', text: userMessage }); // Add to history
                renderChatHistory(); // Render updated history
                chatInput.value = ''; // Clear input

                // Show thinking message
                const thinkingMessageDiv = document.createElement('div');
                thinkingMessageDiv.classList.add('chat-message', 'bot-message', 'thinking-message');
                thinkingMessageDiv.innerHTML = `<p>Thinking...</p>`;
                chatDisplay.appendChild(thinkingMessageDiv);
                chatDisplay.scrollTop = chatDisplay.scrollHeight;

                // Send message to backend
                fetch('http://127.0.0.1:8001/chat', { // Backend URL
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ question: userMessage }),
                })
                .then(response => response.json())
                .then(data => {
                    // Remove thinking message
                    chatDisplay.removeChild(thinkingMessageDiv);
                    // Display bot response
                    const botMessage = data.answer;
                    chatHistory.push({ sender: 'bot', text: botMessage }); // Add to history
                    renderChatHistory(); // Render updated history
                })
                .catch(error => {
                    console.error('Error:', error);
                    chatDisplay.removeChild(thinkingMessageDiv);
                    chatHistory.push({ sender: 'bot', text: 'Error: Could not connect to the chatbot.' }); // Add error to history
                    renderChatHistory(); // Render updated history
                });
            }
        };

        // Send message on button click
        chatSendButton.addEventListener('click', sendMessage);

        // Send message on Enter key press
        chatInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    });
    ```

- [ ] T023 [US3] [MANUAL] Update `website/chatbot.js` to replace the "Open Chat" text button with a Floating Action Button (FAB) using a Robot or Message Icon (SVG). (Update the HTML and CSS in T020/T021 and JS accordingly.)
- [ ] T024 [US3] [MANUAL] Update `website/chatbot.css` to style the chat window to look like a modern messaging app (Rounded corners, distinct colors for User and AI bubbles). (Update the CSS in T021.)
- [ ] T025 [US3] [MANUAL] Verify that the input field clears after the user sends a message in `website/chatbot.js`. (Already implemented in `website/chatbot.js`.)
- [ ] T026 [US3] [MANUAL] Verify that a "Loading..." animation or text is displayed while waiting for the AI response in `website/chatbot.js`. (Already implemented in `website/chatbot.js`.)

---

## Phase 5: Integration and Finalization

**Goal**: Integrate the frontend and backend, and finalize the chatbot feature.

- [ ] T027 [US3] [MANUAL] Modify `website/docusaurus.config.ts` to inject `website/chatbot.css` (via `stylesheets`) and `website/chatbot.js` (via `scripts`) into every Docusaurus page.
- [ ] T028 [US2] Test the end-to-end functionality of the chatbot on a localhost environment.
- [ ] T029 [US2] Verify that the chatbot's responses are based only on the book's content.

**Checkpoint**: Human review of the completed chatbot functionality.
