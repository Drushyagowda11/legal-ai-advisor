# Public Defender AI

Public Defender AI is a FastAPI + HTML/CSS/JS legal guidance app designed for Indian users who need a calm first layer of clarity before speaking to a lawyer, legal aid cell, police station, or government office.

It uses the uploaded legal datasets as its knowledge base:

- `IPC` data
- `CrPC` data
- `Constitution of India` data

The app focuses on legal guidance, not legal advice.

## What it does

- Analyzes a user's problem in simple language
- Classifies the issue into likely legal categories
- Surfaces possible rights involved
- Builds a step-by-step action plan
- Generates document drafts
- Simulates difficult conversations
- Searches the law corpus directly
- Supports English, Hindi, and Kannada UI toggles
- Works in local mode even without an Anthropic key
- Enhances responses with Anthropic when configured

## Project structure

```text
publicdefender/
├── backend/
│   ├── data/
│   │   ├── ipc.json
│   │   ├── crpc.json
│   │   └── constitution_of_india.json
│   ├── __init__.py
│   ├── main.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── templates/index.html
│   └── static/
│       ├── css/style.css
│       └── js/app.js
├── start.sh
└── README.md
```

## Run it in 5 steps

1. Get an Anthropic API key from [Anthropic Console](https://console.anthropic.com/).
2. Create your environment file:

```bash
cd publicdefender/backend
cp .env.example .env
```

3. Edit `.env` and paste your API key:

```env
ANTHROPIC_API_KEY=your_real_key_here
```

4. Install dependencies:

```bash
pip install -r backend/requirements.txt
```

5. Start the server:

```bash
cd publicdefender
bash start.sh
```

On Windows, you can also just double-click:

```text
start.bat
```

Or run Uvicorn directly:

```bash
uvicorn backend.main:app --port 8000 --reload
```

Then open [http://localhost:8000](http://localhost:8000).

## API routes

The backend exposes 7 API routes:

- `GET /api/health`
- `GET /api/search`
- `GET /api/rights/{category}`
- `POST /api/analyze`
- `POST /api/chat`
- `POST /api/generate-document`
- `POST /api/simulate-conversation`

It also serves the frontend from `/`.

## Architecture

### Backend

`backend/main.py`:

- Loads and cleans the uploaded JSON legal datasets
- Builds a searchable in-memory legal corpus
- Uses heuristics for category detection, evidence checklists, timelines, risk analysis, and document recommendations
- Calls Anthropic when `ANTHROPIC_API_KEY` is configured
- Falls back to a local structured guidance mode if Anthropic is unavailable

### Frontend

`frontend/templates/index.html`, `frontend/static/css/style.css`, and `frontend/static/js/app.js` provide:

- Responsive single-page experience
- Home, Analyze, Documents, Rights, and Chat sections
- Rich result cards for analysis insights
- Law search explorer
- Conversation simulator
- Multilingual UI toggle

## Notes

- The legal source files are copied into `backend/data/` so the app is self-contained.
- The multilingual toggle localizes the interface immediately.
- Anthropic improves free-form responses and drafting quality when enabled.
- This project is a legal guidance assistant, not a substitute for a licensed advocate.

## Suggested demo flow

1. Open the app and choose a language.
2. Paste a real-looking user problem into Analyze.
3. Show the case strength score, risk analyzer, and rights references.
4. Generate a complaint or FIR draft.
5. Open Rights and search for a matching IPC, CrPC, or Constitutional reference.
6. Finish with Chat or Conversation Mode.
