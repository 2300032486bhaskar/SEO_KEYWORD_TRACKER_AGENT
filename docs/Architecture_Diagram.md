            ┌──────────────────┐
            │  Streamlit UI     │
            │ (User Input/CSV)  │
            └───────┬──────────┘
                    │
                    ▼
        ┌────────────────────┐
        │ Flask API Backend  │
        │ (/generate, /suggest) │
        └───────┬────────────┘
                │
                ▼
        ┌──────────────────────────────┐
        │  Gemini 1.5 Flash (AI Model) │
        │  Generates SEO Suggestions    │
        └──────────┬───────────────────┘
                   │
                   ▼
        ┌──────────────────────────────┐
        │  Result: Keyword + Rank + AI │
        │  Suggestion + Trend Table     │
        └──────────────────────────────┘
