#!/usr/bin/env python
"""Main entry point for the ETL pipeline."""

import argparse
import sys
from pathlib import Path

from src.pipeline import ETLPipeline
from src.config import DB_PATH


def main():
    """Run the ETL pipeline."""
    parser = argparse.ArgumentParser(
        description="ETL Data Pipeline"
    )
    parser.add_argument(
        "--input",
        type=str,
        required=True,
        help="Path to input CSV file"
    )
    parser.add_argument(
        "--table",
        type=str,
        default="cleaned_data",
        help="Database table name (default: cleaned_data)"
    )
    parser.add_argument(
        "--db",
        type=str,
        default=str(DB_PATH),
        help="Path to SQLite database"
    )
    
    args = parser.parse_args()
    
    # Create pipeline
    pipeline = ETLPipeline(args.db)
    
    # Basic transformation config
    transformation_config = {
        "handle_missing": {
            "strategy": "drop"
        },
        "remove_duplicates": {
            "subset": None
        }
    }
    
    # Run pipeline
    success = pipeline.run(
        args.input,
        table_name=args.table,
        transformation_config=transformation_config
    )
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
