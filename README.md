# Workout & Step Consistency Coach

An AI-powered fitness analytics and coaching application that turns weekly step and workout records into actionable insights. Upload a CSV, explore activity trends, and ask a Google Gemini-powered coach questions about your progress. SQLite stores conversation history so follow-up questions can use previous context.

> **Project status:** Completed as a learning/portfolio project. Update the screenshots, repository links, and deployment URL below before publishing.

## Features

- **CSV upload and validation** — accepts fitness records with `Date`, `Steps`, and `Workout_Minutes` columns.
- **Fitness analytics** — calculates total steps, average daily steps, workout minutes, workout days, workout consistency, and highest/lowest step days.
- **Interactive visualizations** — daily step chart, workout-duration chart, and step-progress trend chart using Plotly.
- **Gemini AI coach** — generates supportive, data-grounded responses to questions about activity and consistency.
- **Conversation memory** — stores questions, answers, and timestamps in SQLite and supplies recent conversation history to Gemini for contextual follow-ups.
- **Streamlit dashboard** — brings data upload, metrics, charts, records, AI chat, and conversation management into one browser-based interface.

## Technology stack

| Area | Technology |
|---|---|
| Language | Python |
| Dashboard | Streamlit |
| Data processing | Pandas, NumPy |
| Charts | Plotly |
| LLM | Google Gemini via `google-genai` |
| Conversation storage | SQLite |
| Environment variables | `python-dotenv` |

## Architecture

The application is organized into small Python modules. The Streamlit app coordinates the workflow, while dedicated modules handle CSV validation, calculations, charts, AI requests, and conversation persistence.

```mermaid
flowchart TD
    U[User] --> UI[Streamlit Dashboard: app.py]
    UI --> CSV[CSV Upload]
    CSV --> CH[modules/csv_handler.py]
    CH --> DF[Validated Fitness DataFrame]
    DF --> AN[modules/analytics.py]
    DF --> VIZ[modules/charts.py]
    AN --> METRICS[Fitness Metrics]
    METRICS --> UI
    VIZ --> UI
    UI --> Q[User Fitness Question]
    Q --> AI[modules/ai_coach.py]
    HIST[(SQLite: database/chat_history.db)] <--> MEM[modules/memory.py]
    MEM --> AI
    METRICS --> AI
    AI <--> GEMINI[Google Gemini API]
    AI --> ANSWER[Coaching Response]
    ANSWER --> MEM
    ANSWER --> UI
```

### Request lifecycle

1. The user uploads a CSV or uses the included sample dataset.
2. `csv_handler.py` checks required columns, validates values and dates, and returns cleaned data.
3. `analytics.py` calculates fitness metrics; `charts.py` builds Plotly figures.
4. The user asks a question in the Streamlit dashboard.
5. `ai_coach.py` retrieves recent conversation history through `memory.py`, combines it with the current metrics and question, and calls Gemini.
6. The response is saved to SQLite and shown in the dashboard.

## Project structure

```text
WorkoutConsistencyCoach/
├── app.py
├── requirements.txt
├── .env                  # Local secrets; do not commit
├── .gitignore
├── data/
│   └── sample_fitness.csv
├── modules/
│   ├── __init__.py       # Optional package marker
│   ├── csv_handler.py
│   ├── analytics.py
│   ├── charts.py
│   ├── ai_coach.py
│   └── memory.py
├── database/
│   └── chat_history.db   # Created locally; do not commit
└── docs/
    └── architecture.md
```

The exact files in your local project may vary. Keep your existing working modules and update this tree if you add or rename files.

## Installation and local setup

### 1. Prerequisites

- Python 3.10 or newer (use a version supported by your installed dependencies).
- Git.
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/).

### 2. Clone the repository

Replace the example URL with your own GitHub repository URL:

```bash
git clone https://github.com/<YOUR-USERNAME>/<YOUR-REPOSITORY>.git
cd WorkoutConsistencyCoach
```

Or download the repository ZIP from GitHub and open the extracted folder in VS Code.

### 3. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can invoke the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Configure Gemini credentials

Create a `.env` file in the project root:

```dotenv
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Use a model identifier currently available to your Gemini API account. Model availability can change, so check the current Gemini API documentation if the configured model is unavailable.

**Security:** Never commit `.env`, paste your API key into source code, or publish it in screenshots, logs, or README files. If a key is exposed, revoke it and create a replacement.

### 6. Check the sample CSV

The sample file should have these column names:

```csv
Date,Steps,Workout_Minutes
2026-12-07,6500,30
2026-12-08,8200,45
2026-12-09,4000,0
```

Each row represents one date. `Steps` and `Workout_Minutes` should be non-negative whole numbers. Use one record per date.

### 7. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL printed in the terminal (normally `http://localhost:8501`).

## CSV format

| Column | Required | Description |
|---|---|---|
| `Date` | Yes | Activity date |
| `Steps` | Yes | Daily step count |
| `Workout_Minutes` | Yes | Workout duration in minutes; blank values are treated as zero by the CSV handler |

Example:

```csv
Date,Steps,Workout_Minutes
2026-12-07,6500,30
2026-12-08,8200,45
2026-12-09,4000,0
2026-12-10,9000,40
```

## Privacy and data handling

- The Gemini API key is read from `.env`; keep that file private.
- Conversation history is stored locally in `database/chat_history.db`.
- Fitness data is sent to Gemini when the user asks for coaching, because the metrics and recent conversation context are included in the prompt.
- Do not upload real personal or sensitive fitness records to a public repository.
- Review the current Google Gemini API terms and privacy documentation before using this project with other people's data.

## Known scope and limitations

- The application provides general activity insights, not medical advice or diagnosis.
- The coaching response depends on the quality and completeness of the uploaded CSV.
- The current conversation-memory implementation retrieves a limited number of recent conversations and includes them in each Gemini prompt; it is not a trained model or permanent model memory.
- The configured Gemini model and SDK API may need updating as Google's API evolves.
- The sample data is illustrative, not a real user's health record.

## Screenshots

Add screenshots of your running application here. Suggested images:

1. `docs/screenshots/dashboard-overview.png`
2. `docs/screenshots/activity-charts.png`
3. `docs/screenshots/ai-coach-chat.png`
4. `docs/screenshots/conversation-history.png`

Example Markdown once screenshots are added:

```markdown
![Dashboard overview](docs/screenshots/dashboard-overview.png)
```

## Future improvements

- Add automated unit tests for CSV validation, analytics, and memory operations.
- Add weekly/monthly date filters and goal tracking.
- Add downloadable reports.
- Add configurable privacy controls and data deletion.
- Add deployment instructions and a public demo link after deployment is verified.

## License

Choose a license before making the repository public. For example, the MIT License is suitable for many open-source portfolio projects, but only add it if you intend to grant those permissions.

## Author

**Your Name**  
GitHub: `https://github.com/<YOUR-USERNAME>`  
LinkedIn: `https://www.linkedin.com/in/<YOUR-LINKEDIN-PROFILE>/`

Replace the placeholders with your own profile links before publishing.
