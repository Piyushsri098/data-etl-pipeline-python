"""Transform module - Cleans and processes data."""

import logging
import pandas as pd
from typing import Optional

logger = logging.getLogger(__name__)


class DataTransformer:
    """Transform and clean data."""
    
    def handle_missing_values(
        self,
        df: pd.DataFrame,
        strategy: str = "drop",
        fill_value: Optional[object] = None
    ) -> pd.DataFrame:
        """
        Handle missing values in the DataFrame.
        
        Args:
            df: Input DataFrame.
            strategy: Strategy to handle missing values ('drop', 'fill').
            fill_value: Value to fill missing data with (used when strategy='fill').
        
        Returns:
            DataFrame with missing values handled.
        """
        logger.info(f"Handling missing values using strategy: {strategy}")
        
        if strategy == "drop":
            df = df.dropna()
            logger.info(f"Dropped rows with missing values. Remaining rows: {len(df)}")
        elif strategy == "fill":
            if fill_value is None:
                fill_value = 0
            df = df.fillna(fill_value)
            logger.info(f"Filled missing values with: {fill_value}")
        
        return df
    
    def convert_data_types(self, df: pd.DataFrame, dtype_mapping: dict) -> pd.DataFrame:
        """
        Convert column data types.
        
        Args:
            df: Input DataFrame.
            dtype_mapping: Dictionary mapping column names to data types.
        
        Returns:
            DataFrame with converted data types.
        """
        logger.info("Converting data types")
        
        for column, dtype in dtype_mapping.items():
            if column in df.columns:
                try:
                    df[column] = df[column].astype(dtype)
                    logger.info(f"Converted column '{column}' to {dtype}")
                except Exception as e:
                    logger.warning(f"Failed to convert '{column}' to {dtype}: {e}")
        
        return df
    
    def filter_columns(self, df: pd.DataFrame, columns: list) -> pd.DataFrame:
        """
        Keep only specified columns.
        
        Args:
            df: Input DataFrame.
            columns: List of column names to keep.
        
        Returns:
            DataFrame with only specified columns.
        """
        logger.info(f"Filtering to columns: {columns}")
        
        missing_cols = [col for col in columns if col not in df.columns]
        if missing_cols:
            logger.warning(f"Columns not found in DataFrame: {missing_cols}")
        
        df = df[[col for col in columns if col in df.columns]]
        logger.info(f"Filtered DataFrame to {len(df.columns)} columns")
        
        return df
    
    def remove_duplicates(self, df: pd.DataFrame, subset: Optional[list] = None) -> pd.DataFrame:
        """
        Remove duplicate rows.
        
        Args:
            df: Input DataFrame.
            subset: Column labels to consider for identifying duplicates.
        
        Returns:
            DataFrame with duplicates removed.
        """
        logger.info("Removing duplicate rows")
        
        initial_count = len(df)
        df = df.drop_duplicates(subset=subset)
        removed_count = initial_count - len(df)
        
        logger.info(f"Removed {removed_count} duplicate rows. Remaining: {len(df)}")
        
        return df
