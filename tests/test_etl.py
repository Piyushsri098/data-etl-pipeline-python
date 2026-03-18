"""Sample tests for ETL pipeline components."""

import pytest
import pandas as pd
from pathlib import Path
import tempfile
import sqlite3

from src.extract import DataExtractor
from src.transform import DataTransformer
from src.load import DataLoader


@pytest.fixture
def sample_csv(tmp_path):
    """Create a sample CSV file for testing."""
    df = pd.DataFrame({
        'id': [1, 2, 3, 4, 5],
        'name': ['Alice', 'Bob', 'Charlie', 'David', None],
        'age': [25, 30, 35, 40, 28],
        'salary': [50000, 60000, 75000, 80000, 55000]
    })
    csv_path = tmp_path / "sample.csv"
    df.to_csv(csv_path, index=False)
    return csv_path


@pytest.fixture
def sample_db(tmp_path):
    """Create a temporary database for testing."""
    db_path = tmp_path / "test.db"
    return db_path


class TestDataExtractor:
    """Test DataExtractor class."""
    
    def test_extract_from_csv(self, sample_csv):
        """Test CSV extraction."""
        extractor = DataExtractor()
        df = extractor.extract_from_csv(sample_csv)
        
        assert len(df) == 5
        assert list(df.columns) == ['id', 'name', 'age', 'salary']
    
    def test_extract_nonexistent_file(self):
        """Test extraction with nonexistent file."""
        extractor = DataExtractor()
        with pytest.raises(FileNotFoundError):
            extractor.extract_from_csv("/nonexistent/path.csv")


class TestDataTransformer:
    """Test DataTransformer class."""
    
    def test_handle_missing_drop(self):
        """Test dropping rows with missing values."""
        df = pd.DataFrame({
            'a': [1, 2, None, 4],
            'b': [5, 6, 7, 8]
        })
        transformer = DataTransformer()
        result = transformer.handle_missing_values(df, strategy="drop")
        
        assert len(result) == 3
        assert result.isnull().sum().sum() == 0
    
    def test_handle_missing_fill(self):
        """Test filling missing values."""
        df = pd.DataFrame({
            'a': [1, 2, None, 4],
            'b': [5, 6, 7, 8]
        })
        transformer = DataTransformer()
        result = transformer.handle_missing_values(df, strategy="fill", fill_value=0)
        
        assert len(result) == 4
        assert result.isnull().sum().sum() == 0
    
    def test_filter_columns(self):
        """Test column filtering."""
        df = pd.DataFrame({
            'a': [1, 2, 3],
            'b': [4, 5, 6],
            'c': [7, 8, 9]
        })
        transformer = DataTransformer()
        result = transformer.filter_columns(df, ['a', 'c'])
        
        assert list(result.columns) == ['a', 'c']
    
    def test_remove_duplicates(self):
        """Test duplicate removal."""
        df = pd.DataFrame({
            'a': [1, 1, 2, 3],
            'b': [4, 4, 5, 6]
        })
        transformer = DataTransformer()
        result = transformer.remove_duplicates(df)
        
        assert len(result) == 3


class TestDataLoader:
    """Test DataLoader class."""
    
    def test_load_to_sqlite(self, sample_db):
        """Test loading data to SQLite."""
        df = pd.DataFrame({
            'id': [1, 2, 3],
            'name': ['Alice', 'Bob', 'Charlie']
        })
        
        loader = DataLoader(sample_db)
        loader.load_to_sqlite(df, 'test_table')
        
        # Verify
        conn = sqlite3.connect(sample_db)
        result = pd.read_sql("SELECT * FROM test_table", conn)
        conn.close()
        
        assert len(result) == 3
        assert list(result.columns) == ['id', 'name']
    
    def test_verify_load(self, sample_db):
        """Test load verification."""
        df = pd.DataFrame({
            'id': [1, 2, 3],
            'value': [10, 20, 30]
        })
        
        loader = DataLoader(sample_db)
        loader.load_to_sqlite(df, 'test_table')
        count = loader.verify_load('test_table')
        
        assert count == 3
