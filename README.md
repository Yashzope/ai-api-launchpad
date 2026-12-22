# AI API Launchpad

Portfolio project comparing **Flask** and **FastAPI** implementations of a lightweight document and prediction API, built with environment-based secret management, Pydantic validation, and a branch/PR Git workflow.

## Tech Stack

- **FastAPI** + **Uvicorn** (ASGI)
- **Flask** (WSGI)
- **Pydantic v2** for request validation and automatic OpenAPI schema generation
- **python-dotenv** for local environment variable management

## Project Structure

```text
ai-api-launchpad/
├── fastapi_app.py      # FastAPI service (port 8000) with Pydantic & Depends auth
├── flask_app.py        # Flask service (port 5000)
├── client_test.py      # Client script for testing the Flask API
├── requirements.txt    # Direct Python dependencies
├── .env.example        # Environment variable template (safe to commit)
└── .gitignore          # Excludes .venv/, __pycache__/, and .env
```

## Setup

1. Clone the repo and create a virtual environment (Python 3.10+):
   ```powershell
   git clone [https://github.com/Yashzope/ai-api-launchpad.git](https://github.com/Yashzope/ai-api-launchpad.git)
   cd ai-api-launchpad
   python -m venv .venv
   .venv\Scripts\activate      # Windows PowerShell
   # source .venv/bin/activate # macOS / Linux
   ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```powershell
   copy .env.example .env      # Windows PowerShell
   # cp .env.example .env      # macOS / Linux
   ```
   Open `.env` and set `API_KEY` to your local key value.

## Running Locally

### FastAPI (`http://127.0.0.1:8000`)
```powershell
uvicorn fastapi_app:app --reload --port 8000
```
Interactive Swagger UI is available at `http://127.0.0.1:8000/docs`.

### Flask (`http://127.0.0.1:5000`)
```powershell
python flask_app.py
```
In a second terminal (with `.venv` active), run `python client_test.py`.

## FastAPI Endpoints

| Method | Path | Description | Auth |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | Service health check | None |
| `POST` | `/documents` | Create a document (Pydantic-validated, returns `201`) | None |
| `GET` | `/documents` | List documents (optional `?tag=` filter) | None |
| `DELETE` | `/documents/{doc_id}` | Delete a document by integer ID (`404` if missing) | None |
| `POST` | `/predict` | Compute a simple word-count relevance score | `x-api-key` header |

### Quick Test (`POST /predict`)

**Windows PowerShell:**
```powershell
'{"text":"rag works"}' | curl.exe -i -X POST [http://127.0.0.1:8000/predict](http://127.0.0.1:8000/predict) -H "Content-Type: application/json" -H "x-api-key: your_api_key_here" -d "@-"
```

**macOS / Linux:**
```bash
curl -i -X POST [http://127.0.0.1:8000/predict](http://127.0.0.1:8000/predict) -H "Content-Type: application/json" -H "x-api-key: your_api_key_here" -d '{"text":"rag works"}'
```

## Notes

- Documents are stored in memory (`docs = {}`), so restarting the server or triggering `--reload` clears stored records.
- Never commit `.env` with real credentials; use `.env.example` for documentation and inject secrets via environment variables in production.