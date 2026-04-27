# Task Manager AI Agent

A natural language task management API powered by an AI agent.
Talk to it like a human and it will create, update, search, and delete your tasks automatically.

## Tech Stack

- **FastAPI** — REST API
- **SQLAlchemy** — ORM
- **SQLite** — Database
- **LangChain** — AI Agent
- **Google Gemini** — LLM (gemini-2.0-flash)
- **Ollama** — Local LLM alternative (llama3.2)

## Project Structure

```
app/
├── database/connection.py   # DB engine and session
├── models/models.py         # SQLAlchemy Task model
├── prompt/prompt.py         # Agent system prompt
├── routes/
│   ├── repository.py        # DB queries
│   └── route.py             # API endpoints
├── tools/task_tools.py      # LangChain tools
├── agent.py                 # Agent setup
├── main.py                  # FastAPI app entry point
└── schema.py                # Pydantic schemas
```

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/pro1.git
cd pro1
```

### 2. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
```
Then open `.env` and add your key:
```
GOOGLE_API_KEY=your_google_api_key_here
```

### 5. Run the server
```bash
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|------------------|-------------------------|
| POST | /chat | Chat with the AI agent |
| POST | /create_task | Create a task |
| GET | /alltask | Get all tasks |
| GET | /task/{title} | Search task by title |
| PATCH | /task/{id} | Update task by ID |
| DELETE | /task/{title} | Delete task by title |

## Example Usage

```json
POST /chat
{
  "user": "create a high priority task to review Q3 report"
}

Response:
{
  "AI": "Done! I've created a high priority task: Review Q3 report."
}
```

## Environment Variables

Create a `.env` file in the root directory:
```
GOOGLE_API_KEY=your_google_api_key_here
```
