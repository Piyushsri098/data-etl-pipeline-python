# Run the pipeline
python main.py --input data/input.csv --table employees

# Run tests
pytest tests/ -v

# View logs
tail -f logs/etl_pipeline.log# Python EDL Pipeline Project

## Project Structure

```
data-etl-pipeline-python/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── config.py             # Configuration settings
│   ├── extract.py            # Data extraction logic
│   ├── transform.py          # Data transformation logic
│   ├── load.py               # Data loading logic
│   └── pipeline.py           # Main pipeline orchestration
├── data/
│   └── input.csv             # Sample input CSV data
├── databases/                # SQLite database storage
├── tests/
│   ├── __init__.py
│   └── test_etl.py          # Unit tests for ETL components
├── logs/                     # Application logs
├── main.py                   # Entry point script
├── requirements.txt          # Python dependencies
├── pytest.ini                # Pytest configuration
├── .env.example              # Example environment variables
├── .gitignore               # Git ignore rules
└── README.md                # Project documentation
```

## Features

- **Extract**: Read data from CSV files
- **Transform**: Handle missing values, convert data types, filter columns, remove duplicates
- **Load**: Store cleaned data into SQLite database
- **Logging**: Comprehensive logging throughout the pipeline
- **Testing**: Unit tests for all components

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment (optional):
   ```bash
   cp .env.example .env
   ```

## Running the Pipeline

```bash
python main.py --input data/input.csv --table cleaned_data --db databases/etl_pipeline.db
```

## Running Tests

```bash
pytest
pytest -v                    # Verbose output
pytest --cov=src            # With coverage report
pytest tests/test_etl.py::TestDataExtractor  # Run specific test class
```

## Configuration

Edit `src/config.py` to customize:
- Database path
- Data directories
- Logging settings
- Batch size and workers

## Example Usage

```python
from src.pipeline import ETLPipeline
from src.config import DB_PATH

# Create and run pipeline
pipeline = ETLPipeline(DB_PATH)
success = pipeline.run(
    csv_file="data/input.csv",
    table_name="employees",
    transformation_config={
        "handle_missing": {"strategy": "drop"},
        "remove_duplicates": {"subset": None}
    }
)
```

## Development

- Logs are saved to: `logs/etl_pipeline.log`
- Database files are saved to: `databases/`
- Unit tests: `tests/test_etl.py`
