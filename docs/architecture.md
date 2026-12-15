# Architecture

## Component responsibilities

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit interface and application orchestration |
| `modules/csv_handler.py` | Read, normalize, validate, and clean CSV records |
| `modules/analytics.py` | Calculate totals, averages, workout days, consistency, and step extrema |
| `modules/charts.py` | Build Plotly charts from the cleaned DataFrame |
| `modules/ai_coach.py` | Build the coaching prompt, call Gemini, and save the response |
| `modules/memory.py` | Initialize SQLite, save conversations, retrieve recent history, and clear history |
| `data/sample_fitness.csv` | Example fitness dataset |
| `database/chat_history.db` | Local SQLite conversation database, created at runtime |

## Data flow

```mermaid
sequenceDiagram
    actor User
    participant App as Streamlit app.py
    participant CSV as csv_handler.py
    participant Analytics as analytics.py
    participant Charts as charts.py
    participant Coach as ai_coach.py
    participant Memory as memory.py / SQLite
    participant Gemini as Gemini API

    User->>App: Upload CSV
    App->>CSV: load_fitness_csv(file)
    CSV-->>App: Clean DataFrame
    App->>Analytics: calculate_fitness_metrics(df)
    Analytics-->>App: Metrics
    App->>Charts: Create chart figures
    Charts-->>App: Plotly figures
    App-->>User: Dashboard, metrics, charts

    User->>App: Ask a question
    App->>Coach: get_fitness_advice(metrics, question)
    Coach->>Memory: get_conversation_history(limit)
    Memory-->>Coach: Recent questions and answers
    Coach->>Gemini: Metrics + history + current question
    Gemini-->>Coach: Coaching response
    Coach->>Memory: save_conversation(question, response)
    Memory-->>Coach: Saved
    Coach-->>App: Response
    App-->>User: Display response
```

## Storage model

The SQLite database contains a `chat_history` table:

| Column | Type | Purpose |
|---|---|---|
| `id` | INTEGER primary key | Conversation row identifier |
| `user_question` | TEXT | User's question |
| `ai_response` | TEXT | Gemini's response |
| `created_at` | TEXT | Local timestamp stored as ISO-formatted text |

The database file is generated locally at `database/chat_history.db`. It should normally be excluded from Git.
