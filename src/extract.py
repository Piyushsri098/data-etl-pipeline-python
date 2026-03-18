"""Extract module - Reads data from CSV files."""

import logging
import pandas as pd
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


class DataExtractor:
    """Extract data from CSV files."""
    
    def __init__(self, encoding: str = "utf-8"):
        """
        Initialize the DataExtractor.
        
        Args:
            encoding: File encoding for CSV reading.
        """
        self.encoding = encoding
    
    def extract_from_csv(
        self,
        file_path: str | Path,
        usecols: Optional[list] = None,
        nrows: Optional[int] = None
    ) -> pd.DataFrame:
        """
        Extract data from a CSV file.
        
        Args:
            file_path: Path to the CSV file.
            usecols: List of column names to read (None = all).
            nrows: Number of rows to read (None = all).
        
        Returns:
            DataFrame with extracted data.
        
        Raises:
            FileNotFoundError: If file does not exist.
            pd.errors.ParserError: If CSV cannot be parsed.
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            logger.error(f"File not found: {file_path}")
            raise FileNotFoundError(f"File not found: {file_path}")
        
        try:
            logger.info(f"Extracting data from {file_path}")
            df = pd.read_csv(
                file_path,
                encoding=self.encoding,
                usecols=usecols,
                nrows=nrows
            )
            logger.info(f"Successfully extracted {len(df)} rows and {len(df.columns)} columns")
            return df
        except pd.errors.ParserError as e:
            logger.error(f"Error parsing CSV file: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during extraction: {e}")
            raise
