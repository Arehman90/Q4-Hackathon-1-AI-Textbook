# Implementation Plan: RAG Chatbot

**Branch**: `6-rag-chatbot` | **Date**: 2025-12-11 | **Spec**: [specs/6-rag-chatbot/spec.md](specs/6-rag-chatbot/spec.md)
**Input**: Feature specification from `specs/6-rag-chatbot/spec.md`

## Summary

This plan outlines the architecture and implementation strategy for a Retrieval-Augmented Generation (RAG) chatbot integrated into the Docusaurus-based AI textbook. The chatbot will answer user questions based solely on the book's content by fetching relevant chunks from a Qdrant Cloud vector database and using the Gemini 1.5 Flash model for response generation. The project consists of a data ingestion script, a FastAPI backend, and a React-based frontend component.

## Technical Context

**Language/Version**: Python 3.9+ (for FastAPI backend and ingestion), TypeScript/React (for frontend)
**Primary Dependencies**: FastAPI, Qdrant, Cohere, `openai-agents-sdk`, Docusaurus, React
**Storage**: Qdrant Cloud
**Testing**: Manual testing of the ingestion script and the chatbot on a localhost environment.
**Target Platform**: Web (Docusaurus)
**Project Type**: Web application (backend API, frontend component, and ingestion script)
**Constraints**: Strict adherence to book context, secure handling of environment variables, use of specified technical stack.

## Architectural Plan

The system will consist of three main components:
1.  **Data Ingestion Script**: A standalone Python script that crawls the sitemap, scrapes content, generates embeddings using Cohere, and uploads the data to Qdrant Cloud.
2.  **RAG Backend (FastAPI)**: An API with an endpoint to handle chat requests. It will orchestrate question embedding, retrieval from Qdrant, and response generation with Gemini 1.5 Flash via the `openai-agents-sdk`.
3.  **Frontend (React)**: A floating React chatbot component that will be embedded into the Docusaurus site.

## API Flow

1.  The user types a question into the React chatbot component.
2.  The frontend sends a POST request to the FastAPI backend's `/chat` endpoint with the user's question.
3.  The FastAPI backend receives the request.
4.  The backend embeds the user's question into a vector using the Cohere `embed-english-v3.0` model.
5.  The backend queries the Qdrant Cloud vector database with the question vector to retrieve the most relevant content chunks.
6.  The backend constructs a prompt for the Gemini 1.5 Flash model, including the user's question and the retrieved content chunks, with a strict instruction to answer only based on the provided context.
7.  The backend uses the `openai-agents-sdk` to send the prompt to the Gemini 1.5 Flash model.
8.  The backend returns the LLM's response to the frontend.
9.  The frontend displays the response in the chat interface.

## Frontend-Backend Interaction Plan

-   **Frontend**: A React component rendered within the Docusaurus theme.
-   **Backend**: A FastAPI API running on localhost.
-   **Communication**: The frontend will use `fetch` or `axios` to make POST requests to the backend. CORS will be enabled in the FastAPI backend to allow requests from the Docusaurus development server.

## File Responsibilities

-   `.env`: A file at the root of the `ai-backend` to store API keys (Gemini, Cohere, Qdrant).
-   `ai-backend/ingest.py`: The data ingestion script.
-   `ai-backend/api.py`: The FastAPI backend application.
-   `ai-backend/requirements.txt`: Python dependencies for the backend and ingestion script.
-   `website/src/theme/Chatbot/`: A new directory for the React chatbot component.
    -   `index.tsx`: The main React component for the chatbot UI.
    -   `styles.module.css`: CSS modules for styling the chatbot.
-   `website/src/theme/Root.tsx`: This Docusaurus theme file will be modified to wrap the site with the chatbot component.

## Hackathon-Friendly Decisions

-   **Environment Variables**: All API keys will be managed through a `.env` file for secure and easy configuration.
-   **React Component**: A simple, self-contained React component for the chatbot UI will allow for easy integration into Docusaurus.
-   **Single API Endpoint**: A single `/chat` endpoint will handle all chatbot interactions.
-   **Simplified Error Handling**: Focus on clear error messages for the demo rather than complex retry logic.
-   **Theme Swizzling**: Using Docusaurus's theme swizzling mechanism to inject the React component is a clean and standard way to extend the UI.
