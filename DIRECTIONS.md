# Directions — ObsidianFlux-DataAlchemist

## What this is
CSV/JSON data alchemy agent. Describes schema, proposes transforms, and can emit cleaned CSV via LLM-guided rules (deterministic apply step).

## Setup
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env` → `OPENAI_API_KEY`

## Run
```bash
python -m src.main analyze samples/demo.csv
python -m src.main transform samples/demo.csv --out output/clean.csv
```

## API keys
| Variable | Required | Source |
|----------|----------|--------|
| OPENAI_API_KEY | Yes | https://platform.openai.com/api-keys |
