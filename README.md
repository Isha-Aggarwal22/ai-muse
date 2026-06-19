# AI-MUSE: Multi-Model Chatbot

AI-MUSE is a multi-model chatbot application that allows users to interact with different AI models through a single interface. Users can select a model and receive responses from the chosen AI provider.

## Features

* Modern chatbot interface built with React
* Model selection support

  * Gemini
  * OpenAI (In Progress)
  * Claude (In Progress)
* Real-time AI responses
* FastAPI backend integration
* REST API architecture
* Responsive user interface
* Dark mode support

---

## Tech Stack

### Frontend

* React
* TypeScript
* Tailwind CSS
* TanStack Router
* Radix UI
* Vite

### Backend

* FastAPI
* Python
* Pydantic
* Uvicorn

### AI Models

* Google Gemini API
* OpenAI API (Planned)
* Anthropic Claude API (Planned)

---

## Project Structure

```text
ai-muse/
│
├── src/
│   ├── components/
│   ├── routes/
│   ├── hooks/
│   └── lib/
│
├── backend/
│   ├── services/
│   │   ├── gemini_service.py
│   │   ├── openai_service.py
│   │   └── claude_service.py
│   │
│   ├── models/
│   ├── routers/
│   ├── .env
│   └── main.py
│
└── README.md
```

---

## Architecture

```text
Frontend (React)
        │
        ▼
FastAPI Backend
        │
        ▼
Model Router
 ┌─────────────┬─────────────┬─────────────┐
 ▼             ▼             ▼
Gemini      OpenAI       Claude
 API          API          API
```

---

## API Endpoint

### POST /chat

Request:

```json
{
  "message": "What is FastAPI?",
  "model": "gemini"
}
```

Response:

```json
{
  "response": "FastAPI is a modern Python framework..."
}
```

---

## Environment Variables

Create a `.env` file inside the backend folder.

```env
GEMINI_API_KEY=your_api_key_here
OPENAI_API_KEY=your_api_key_here
CLAUDE_API_KEY=your_api_key_here
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd ai-muse
```

### Frontend Setup

```bash
npm install
npm run dev
```

### Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn main:app --reload
```

---

## Current Status

### Completed

* Frontend chatbot UI
* FastAPI backend
* Gemini integration
* Frontend-backend communication
* Model selection interface

### In Progress

* OpenAI integration
* Claude integration
* Chat history persistence
* Authentication

---

## Author

Isha Aggarwal

B.Tech CSE (AI & ML)

The NorthCap University
