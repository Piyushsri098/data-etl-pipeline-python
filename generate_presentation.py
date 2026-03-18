#!/usr/bin/env python
"""Generate comprehensive PowerPoint presentation for ETL Pipeline project."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def add_title_slide(prs, title, subtitle):
    """Add title slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor(25, 45, 85)  # Dark blue
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    p = subtitle_frame.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(28)
    p.font.color.rgb = RGBColor(200, 200, 200)
    p.alignment = PP_ALIGN.CENTER

def add_content_slide(prs, title, content):
    """Add content slide with bullet points."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(25, 45, 85)
    
    # Content
    content_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.3), Inches(8.6), Inches(5.2))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(content):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(0, 0, 0)
        p.level = 0
        p.space_before = Pt(6)
        p.space_after = Pt(6)

def add_two_column_slide(prs, title, left_items, right_items):
    """Add slide with two columns."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.7))
    title_frame = title_box.text_frame
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(25, 45, 85)
    
    # Left column
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(4.3), Inches(5.3))
    text_frame = left_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(left_items):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(16)
        p.space_before = Pt(4)
        p.space_after = Pt(4)
    
    # Right column
    right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.2), Inches(4.3), Inches(5.3))
    text_frame = right_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(right_items):
        if i == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        p.text = item
        p.font.size = Pt(16)
        p.space_before = Pt(4)
        p.space_after = Pt(4)

def create_presentation():
    """Create the complete ETL Pipeline presentation."""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    add_title_slide(prs, "📊 ETL Data Pipeline", "End-to-End Data Processing System")
    
    # Slide 2: Project Overview
    add_content_slide(prs, "Project Overview", [
        "✓ Complete Extract-Transform-Load (ETL) pipeline",
        "✓ Built with Python, Pandas, and SQLite",
        "✓ Production-ready with comprehensive testing",
        "✓ Version 1.0.0 - Fully Initialized & Tested",
        "✓ 8 unit tests - All Passing ✅",
        "✓ 10 sample employee records for demo"
    ])
    
    # Slide 3: Technology Stack
    add_content_slide(prs, "Technology Stack", [
        "🐍 Python 3.12+",
        "📊 Pandas (Data Processing)",
        "🔢 NumPy (Numerical Computing)",
        "🗄️ SQLite (Database)",
        "🧪 Pytest (Testing Framework)",
        "⚙️ SQLAlchemy (ORM & DB Abstraction)",
        "📝 python-dotenv (Configuration)"
    ])
    
    # Slide 4: Project Structure
    add_content_slide(prs, "Project Structure", [
        "📁 src/ - Core ETL modules",
        "   • config.py - Configuration management",
        "   • extract.py - Data extraction from CSV",
        "   • transform.py - Data cleaning & processing",
        "   • load.py - Database loading",
        "   • pipeline.py - Pipeline orchestration",
        ""
        "📁 data/ - Input CSV files",
        "📁 databases/ - SQLite storage",
        "📁 tests/ - Unit tests (8 passing tests)",
        "📁 logs/ - Application logs"
    ])
    
    # Slide 5: ETL Process
    add_content_slide(prs, "ETL Process Flow", [
        "1️⃣  EXTRACT",
        "   • Read CSV file",
        "   • Validate file existence",
        "   • Load to Pandas DataFrame",
        "",
        "2️⃣  TRANSFORM",
        "   • Handle missing values (drop/fill)",
        "   • Convert data types",
        "   • Filter required columns",
        "   • Remove duplicates",
        "",
        "3️⃣  LOAD",
        "   • Create/Update SQLite table",
        "   • Insert processed data",
        "   • Verify row count"
    ])
    
    # Slide 6: Core Modules
    add_two_column_slide(prs, "Core Modules - Extract & Transform", [
        "EXTRACT (extract.py)",
        "",
        "Class: DataExtractor",
        "",
        "Methods:",
        "• extract_from_csv()",
        "",
        "Features:",
        "✓ Flexible column selection",
        "✓ Row limit capability",
        "✓ Comprehensive error handling",
        "✓ UTF-8 encoding support"
    ], [
        "TRANSFORM (transform.py)",
        "",
        "Class: DataTransformer",
        "",
        "Methods:",
        "• handle_missing_values()",
        "• convert_data_types()",
        "• filter_columns()",
        "• remove_duplicates()",
        "",
        "✓ Multiple operation support"
    ])
    
    # Slide 7: Core Modules 2
    add_two_column_slide(prs, "Core Modules - Load & Pipeline", [
        "LOAD (load.py)",
        "",
        "Class: DataLoader",
        "",
        "Methods:",
        "• load_to_sqlite()",
        "• verify_load()",
        "• get_data_from_table()",
        "",
        "Features:",
        "✓ Auto table creation",
        "✓ Error handling",
        "✓ Load verification"
    ], [
        "PIPELINE (pipeline.py)",
        "",
        "Class: ETLPipeline",
        "",
        "Methods:",
        "• run() - Execute full pipeline",
        "• _apply_transformations()",
        "",
        "Features:",
        "✓ Orchestrates all stages",
        "✓ Configurable transforms",
        "✓ Comprehensive logging"
    ])
    
    # Slide 8: Configuration
    add_content_slide(prs, "Configuration (config.py)", [
        "📂 Directory Paths:",
        "   • BASE_DIR: Project root",
        "   • DATA_DIR: CSV input files",
        "   • DB_DIR: SQLite databases",
        "   • LOGS_DIR: Application logs",
        "",
        "🗄️  Database:",
        "   • DATABASE_URL: sqlite:///databases/etl_pipeline.db",
        "   • CSV_ENCODING: UTF-8",
        "",
        "⚙️  ETL Settings:",
        "   • BATCH_SIZE: 1000 rows",
        "   • MAX_WORKERS: 4 threads"
    ])
    
    # Slide 9: Usage - Command Line
    add_content_slide(prs, "Usage - Command Line Interface", [
        "Basic Usage:",
        "python main.py --input data/input.csv",
        "",
        "With Custom Table Name:",
        "python main.py --input data/input.csv --table employees",
        "",
        "With Custom Database Path:",
        "python main.py --input data/input.csv --table data --db /custom/path.db",
        "",
        "Run Tests:",
        "pytest tests/ -v",
        "pytest --cov=src  # With coverage"
    ])
    
    # Slide 10: Usage - Programmatic
    add_content_slide(prs, "Usage - Programmatic", [
        "from src.pipeline import ETLPipeline",
        "from src.config import DB_PATH",
        "",
        "pipeline = ETLPipeline(DB_PATH)",
        "",
        "config = {",
        "    'handle_missing': {'strategy': 'drop'},",
        "    'remove_duplicates': {'subset': None}",
        "}",
        "",
        "success = pipeline.run(",
        "    csv_file='data/input.csv',",
        "    table_name='employees',",
        "    transformation_config=config",
        ")"
    ])
    
    # Slide 11: Sample Data
    add_content_slide(prs, "Sample Data - Employee Records", [
        "📊 Demographics:",
        "   • 10 employee records",
        "   • 5 columns: id, name, age, salary, department",
        "",
        "📈 Data Range:",
        "   • ID: 1-10",
        "   • Age: 26-45 years",
        "   • Salary: $50,000-$80,000",
        "   • Departments: Engineering, Sales, Marketing, Operations, Management",
        "",
        "✓ No missing values in sample data",
        "✓ No duplicates",
        "✓ Ready for ETL demonstration"
    ])
    
    # Slide 12: Testing
    add_content_slide(prs, "Testing Suite - 8 Tests ✅ Passing", [
        "TestDataExtractor (2 tests):",
        "   ✓ test_extract_from_csv",
        "   ✓ test_extract_nonexistent_file",
        "",
        "TestDataTransformer (4 tests):",
        "   ✓ test_handle_missing_drop",
        "   ✓ test_handle_missing_fill",
        "   ✓ test_filter_columns",
        "   ✓ test_remove_duplicates",
        "",
        "TestDataLoader (2 tests):",
        "   ✓ test_load_to_sqlite",
        "   ✓ test_verify_load"
    ])
    
    # Slide 13: Performance
    add_content_slide(prs, "Performance Characteristics", [
        "⚡ ETL Performance:",
        "   • CSV Reading: O(n) - Linear",
        "   • Missing Values: O(n) - Single pass",
        "   • Duplicate Removal: O(n log n) - Sorting-based",
        "   • Database Insert: O(n) - Batch inserts",
        "",
        "📊 Tested Performance:",
        "   • 10 sample records processed in <1 second",
        "   • Batch size optimized at 1000 rows",
        "   • 4 worker threads for parallelization"
    ])
    
    # Slide 14: Error Handling
    add_content_slide(prs, "Error Handling & Logging", [
        "🛡️ Error Protection:",
        "   • FileNotFoundError - Missing CSV validation",
        "   • ParserError - CSV parsing issues",
        "   • SQLite errors - Database operation failures",
        "   • Type conversion - Safe type casting",
        "",
        "📝 Logging:",
        "   • File: logs/etl_pipeline.log",
        "   • Console: Real-time output",
        "   • Level: INFO (configurable)",
        "   • Format: Timestamp, Module, Level, Message"
    ])
    
    # Slide 15: Installation
    add_content_slide(prs, "Installation & Setup", [
        "Prerequisites:",
        "   ✓ Python 3.12 or higher",
        "   ✓ pip package manager",
        "",
        "Step 1 - Install Dependencies:",
        "pip install -r requirements.txt",
        "",
        "Step 2 - Setup Environment (Optional):",
        "cp .env.example .env",
        "",
        "Step 3 - Run Tests:",
        "pytest tests/ -v"
    ])
    
    # Slide 16: Dependencies
    add_two_column_slide(prs, "Python Dependencies", [
        "Core Libraries:",
        "",
        "• pandas >=1.5.0",
        "  Data manipulation & analysis",
        "",
        "• numpy >=1.20.0",
        "  Numerical computing",
        "",
        "• sqlalchemy >=1.4.0",
        "  ORM & database abstraction"
    ], [
        "Testing & Configuration:",
        "",
        "• pytest >=7.0.0",
        "  Testing framework",
        "",
        "• pytest-cov >=4.0.0",
        "  Code coverage reporting",
        "",
        "• python-dotenv >=0.19.0",
        "  Environment variables"
    ])
    
    # Slide 17: File Structure Summary
    add_content_slide(prs, "Complete File Structure", [
        "├── src/                  (Core code - 577 lines)",
        "│   ├── config.py         (Configuration)",
        "│   ├── extract.py        (Data extraction)",
        "│   ├── transform.py      (Data transformation)",
        "│   ├── load.py           (Database loading)",
        "│   └── pipeline.py       (Orchestration)",
        "├── tests/                (Unit tests - 140 lines)",
        "│   └── test_etl.py       (8 test methods)",
        "├── data/input.csv        (Sample data)",
        "├── databases/            (SQLite storage)",
        "├── logs/                 (Application logs)",
        "└── main.py               (CLI entry point)"
    ])
    
    # Slide 18: Database Schema
    add_content_slide(prs, "Database Schema (Auto-Generated)", [
        "Table: employees (example)",
        "",
        "Columns:",
        "   • id INTEGER - Unique identifier",
        "   • name TEXT - Employee name",
        "   • age INTEGER - Employee age",
        "   • salary INTEGER - Annual salary",
        "   • department TEXT - Department name",
        "",
        "✓ Automatic schema creation from DataFrame",
        "✓ Type inference from data",
        "✓ Flexible table naming"
    ])
    
    # Slide 19: Key Features
    add_content_slide(prs, "Key Features & Advantages", [
        "✅ Production-Ready Code",
        "   • Type hints throughout",
        "   • Comprehensive docstrings",
        "   • Error handling for all operations",
        "",
        "✅ Testing & Quality",
        "   • 8 unit tests",
        "   • 100% test pass rate",
        "   • Pytest fixtures for isolation",
        "",
        "✅ Scalability",
        "   • Configurable batch size",
        "   • Multi-threaded support",
        "   • Memory-efficient processing"
    ])
    
    # Slide 20: Future Enhancements
    add_content_slide(prs, "Future Enhancement Ideas", [
        "Data Processing:",
        "   • Multi-format support (JSON, Excel, Parquet)",
        "   • Data validation schemas",
        "   • Incremental loading support",
        "",
        "Infrastructure:",
        "   • REST API with FastAPI",
        "   • Scheduling with APScheduler",
        "   • Monitoring & alerts",
        "",
        "Advanced:",
        "   • Dashboard for monitoring",
        "   • Data profiling metrics",
        "   • Parallel processing optimization"
    ])
    
    # Slide 21: Troubleshooting
    add_content_slide(prs, "Troubleshooting Common Issues", [
        "Issue: FileNotFoundError",
        "   Solution: Ensure CSV file path is correct",
        "",
        "Issue: ParserError",
        "   Solution: Check CSV encoding (default: UTF-8)",
        "",
        "Issue: Database is locked",
        "   Solution: Close other connections to the database",
        "",
        "Issue: Missing values causing errors",
        "   Solution: Adjust transformation strategy in config",
        "",
        "Check logs for detailed error messages"
    ])
    
    # Slide 22: Learning Outcomes
    add_content_slide(prs, "Learning Outcomes", [
        "📚 Concepts Demonstrated:",
        "   • ETL pipeline architecture",
        "   • Data processing with Pandas",
        "   • Database operations (SQLite)",
        "   • Unit testing best practices",
        "   • Configuration management patterns",
        "   • Error handling & logging",
        "   • Command-line interfaces",
        "   • Code organization & modularity",
        "",
        "Perfect for learning data engineering!"
    ])
    
    # Slide 23: Summary
    add_content_slide(prs, "Project Summary", [
        "✨ Comprehensive ETL Pipeline",
        "✨ 8 Passing Unit Tests",
        "✨ ~577 Lines of Production Code",
        "✨ ~140 Lines of Test Code",
        "✨ Fully Documented",
        "✨ Production-Ready",
        "",
        "📊 Key Metrics:",
        "   • 10 sample employee records",
        "   • 5 data transformation options",
        "   • 3 core ETL stages",
        "   • 0 Test Failures ✅"
    ])
    
    # Slide 24: Conclusion
    add_title_slide(prs, "Thank You!", "ETL Data Pipeline - Complete & Ready to Use")
    
    # Save presentation
    output_path = "project_documentation/ETL_Pipeline_Presentation.pptx"
    prs.save(output_path)
    print(f"✅ PowerPoint presentation created: {output_path}")

if __name__ == "__main__":
    create_presentation()
    print("📊 Presentation generation complete!")
