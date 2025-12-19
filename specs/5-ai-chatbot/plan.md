# Implementation Plan: Book-based AI Chatbot

**Branch**: `5-ai-chatbot` | **Date**: 2025-12-11 | **Spec**: [specs/5-ai-chatbot/spec.md](specs/5-ai-chatbot/spec.md)
**Input**: Feature specification from `specs/5-ai-chatbot/spec.md`

## Summary

This plan outlines the architecture and implementation strategy for a retrieval-based AI chatbot integrated into the existing Docusaurus-based textbook. The chatbot will answer user questions based solely on the book's content, which is already embedded in a ChromaDB vector database. The backend will be a FastAPI application, and the frontend will be a simple HTML/CSS/JS side panel.

## Technical Context

**Language/Version**: Python 3.9+ (for FastAPI backend), HTML/CSS/JavaScript (for frontend)
**Primary Dependencies**: FastAPI, ChromaDB, an LLM for generation (e.g., via an API like OpenAI's), Docusaurus
**Storage**: ChromaDB (existing)
**Testing**: Manual testing of the chatbot on a localhost environment.
**Target Platform**: Web (Docusaurus)
**Project Type**: Web application (backend API and frontend component)
**Constraints**: Use existing FastAPI backend and ChromaDB. No model training. Simple frontend. Avoid over-engineering for this hackathon project.

## Constitution Check

-   **Technical Accuracy**: High. The chatbot's responses will be based on the book's content.
-   **Clarity for Students**: High. The chatbot is intended to clarify concepts for students.
-   **Consistency**: N/A
-   **Code Correctness**: High. The backend logic will be straightforward retrieval and generation.
-   **Visual-First Learning**: N/A

## Architectural Plan

The system will be composed of three main parts:
1.  **Frontend**: A simple HTML/CSS/JS side panel that will be injected into every Docusaurus page. It will handle user input and display the conversation.
2.  **Backend (FastAPI)**: An API with a single endpoint to handle chat requests. It will orchestrate the retrieval from ChromaDB and generation of the response from the LLM.
3.  **Vector Database (ChromaDB)**: The existing ChromaDB instance containing the book's content embeddings.

## API Flow

1.  The user types a question into the frontend chat panel and hits "send."
2.  The frontend sends a POST request to the FastAPI backend with the user's question.
3.  The FastAPI backend receives the request.
4.  The backend embeds the user's question into a vector using a sentence-transformer model.
5.  The backend queries the ChromaDB vector database with the question vector to retrieve the most relevant content chunks from the book.
6.  The backend constructs a prompt for the LLM, including the user's question and the retrieved content chunks. The prompt will explicitly instruct the LLM to answer the question based *only* on the provided context.
7.  The backend sends the prompt to the LLM API and receives the generated response.
8.  The backend returns the LLM's response to the frontend.
9.  The frontend displays the response in the chat panel.

## Frontend-Backend Interaction Plan

-   **Frontend**: A static HTML/CSS/JS component.
-   **Backend**: A FastAPI API running on localhost.
-   **Communication**: The frontend will use the `fetch` API to make POST requests to the backend. CORS (Cross-Origin Resource Sharing) will need to be enabled in the FastAPI backend to allow requests from the Docusaurus development server.

## File Responsibilities

-   `website/static/chatbot/`: This directory will contain the frontend files for the chatbot.
    -   `chatbot.html`: The HTML structure for the chat panel.
    -   `chatbot.css`: The CSS for styling the chat panel.
    -   `chatbot.js`: The JavaScript for handling user input, sending requests to the backend, and displaying the conversation.
-   `website/docusaurus.config.ts`: This file will be modified to inject the `chatbot.html`, `chatbot.css`, and `chatbot.js` into every Docusaurus page.
-   `ai-backend/api.py`: This existing FastAPI file will be modified to add a new endpoint (e.g., `/chat`) that handles the chatbot logic.
-   `ai-backend/vector_store.py`: This existing file, which handles ChromaDB interactions, will be used by `api.py` to retrieve content chunks.
-   `ai-backend/requirements.txt`: This file will be updated to include any new Python dependencies (e.g., for the LLM API).

## Hackathon-Friendly Decisions

-   **No User Authentication**: The chatbot will be anonymous and session-based (chat history will be cleared on page refresh).
-   **Simple Frontend**: No complex frontend frameworks will be used. The chatbot will be a simple, self-contained HTML/CSS/JS component.
-   **Single API Endpoint**: A single endpoint will be sufficient for the chatbot's functionality.
-   **Hardcoded LLM API Key**: For the hackathon demo, the LLM API key will be hardcoded in the backend. This is not a production-ready practice but is acceptable for a local demo.
-   **Manual Frontend Injection**: The chatbot frontend will be manually injected into the Docusaurus pages via the configuration, which is a simple and effective method for this project.
