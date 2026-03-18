"""Load module - Stores data into database."""

import logging
import pandas as pd
import sqlite3
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


class DataLoader:
    """Load data into SQLite database."""
    
    def __init__(self, db_path: str | Path):
        """
        Initialize the DataLoader.
        
        Args:
            db_path: Path to SQLite database file.
        """
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
    
    def load_to_sqlite(
        self,
        df: pd.DataFrame,
        table_name: str,
        if_exists: str = "replace"
    ) -> None:
        """
        Load DataFrame into SQLite database.
        
        Args:
            df: DataFrame to load.
            table_name: Name of the table to create/update.
            if_exists: How to behave if table exists ('fail', 'replace', 'append').
        
        Raises:
            sqlite3.Error: If database operation fails.
        """
        try:
            logger.info(f"Loading {len(df)} rows into table '{table_name}'")
            
            conn = sqlite3.connect(self.db_path)
            df.to_sql(table_name, conn, if_exists=if_exists, index=False)
            conn.commit()
            conn.close()
            
            logger.info(f"Successfully loaded data into table '{table_name}'")
        except sqlite3.Error as e:
            logger.error(f"Database error: {e}")
            raise
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            raise
    
    def verify_load(self, table_name: str) -> int:
        """
        Verify data was loaded by checking row count.
        
        Args:
            table_name: Name of the table to verify.
        
        Returns:
            Number of rows in the table.
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
            count = cursor.fetchone()[0]
            conn.close()
            
            logger.info(f"Table '{table_name}' contains {count} rows")
            return count
        except Exception as e:
            logger.error(f"Error verifying load: {e}")
            return 0
    
    def get_data_from_table(self, table_name: str) -> Optional[pd.DataFrame]:
        """
        Retrieve data from a table.
        
        Args:
            table_name: Name of the table to read.
        
        Returns:
            DataFrame with table data or None if error.
        """
        try:
            conn = sqlite3.connect(self.db_path)
            df = pd.read_sql(f"SELECT * FROM {table_name}", conn)
            conn.close()
            return df
        except Exception as e:
            logger.error(f"Error retrieving data from table: {e}")
            return None
