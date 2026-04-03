# Repository Info: data-etl-pipeline-python

## Purpose
A simple ETL pipeline written in Python using pandas + SQLite.

## Structure
- `main.py` - CLI entrypoint
- `src/` - pipeline code (extract, transform, load, config)
- `tests/` - pytest tests
- `requirements.txt` - dependencies

## Docker setup created
- `fixed.Dockerfile` (reconstructed safe build)
- `.dockerignore`

## Run locally (without Docker)
1. `python -m venv .venv`
2. `.venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `python main.py --input data/input.csv`
