"""Main ETL pipeline orchestration."""

import logging
import pandas as pd
from pathlib import Path
from typing import Optional

from src.extract import DataExtractor
from src.transform import DataTransformer
from src.load import DataLoader
from src.config import DATABASE_URL, LOG_FILE, LOGS_DIR

# Setup logging
LOGS_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class ETLPipeline:
    """Orchestrate the complete ETL process."""
    
    def __init__(self, db_path: str | Path):
        """
        Initialize the ETL pipeline.
        
        Args:
            db_path: Path to the SQLite database.
        """
        self.extractor = DataExtractor()
        self.transformer = DataTransformer()
        self.loader = DataLoader(db_path)
        logger.info("ETL Pipeline initialized")
    
    def run(
        self,
        csv_file: str | Path,
        table_name: str = "cleaned_data",
        transformation_config: Optional[dict] = None
    ) -> bool:
        """
        Execute the complete ETL pipeline.
        
        Args:
            csv_file: Path to input CSV file.
            table_name: Name of the output table.
            transformation_config: Configuration for transformations (optional).
        
        Returns:
            True if pipeline completed successfully, False otherwise.
        """
        try:
            logger.info("===== Starting ETL Pipeline =====")
            
            # Extract
            logger.info("----- EXTRACT -----")
            df = self.extractor.extract_from_csv(csv_file)
            logger.info(f"Shape: {df.shape}")
            
            # Transform
            logger.info("----- TRANSFORM -----")
            if transformation_config:
                df = self._apply_transformations(df, transformation_config)
            else:
                logger.info("No transformation config provided, skipping transformations")
            
            logger.info(f"Transformed shape: {df.shape}")
            
            # Load
            logger.info("----- LOAD -----")
            self.loader.load_to_sqlite(df, table_name, if_exists="replace")
            row_count = self.loader.verify_load(table_name)
            
            logger.info("===== ETL Pipeline Completed Successfully =====")
            return row_count > 0
        
        except Exception as e:
            logger.error(f"ETL Pipeline failed: {e}")
            return False
    
    def _apply_transformations(
        self,
        df: pd.DataFrame,
        config: dict
    ) -> pd.DataFrame:
        """
        Apply transformations based on configuration.
        
        Args:
            df: Input DataFrame.
            config: Transformation configuration dictionary.
        
        Returns:
            Transformed DataFrame.
        """
        if "handle_missing" in config:
            missing_config = config["handle_missing"]
            df = self.transformer.handle_missing_values(
                df,
                strategy=missing_config.get("strategy", "drop"),
                fill_value=missing_config.get("fill_value")
            )
        
        if "convert_types" in config:
            df = self.transformer.convert_data_types(df, config["convert_types"])
        
        if "filter_columns" in config:
            df = self.transformer.filter_columns(df, config["filter_columns"])
        
        if "remove_duplicates" in config:
            duplicate_config = config["remove_duplicates"]
            df = self.transformer.remove_duplicates(
                df,
                subset=duplicate_config.get("subset")
            )
        
        return df
