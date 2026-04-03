# 📊 End-to-End ETL Data Pipeline using Python & SQL

A compact Python project that demonstrates a full **Extract, Transform, Load (ETL)** workflow with `pandas`, `SQLite`, and a sample CSV dataset. It now also includes an **optional Azure IAM / Microsoft Entra ID starter** for professional cloud-ready setup.

## ✨ Features
- CSV data extraction with validation
- Simple data cleaning and deduplication
- SQLite loading and verification
- Pytest coverage for core ETL behavior
- Optional Azure IAM starter helpers for secure local auth setup

## ⚙️ Tech Stack
- Python
- Pandas
- SQLite
- Pytest
- `python-dotenv`
- `azure-identity` and `msal` for Azure-ready auth scaffolding

## 📁 Project Structure
```text
src/                 Core ETL and Azure IAM helper modules
scripts/             Safe runnable utility scripts
data/                Input CSV data
Databases/           SQLite outputs
tests/               Automated tests
```

## ▶️ Quick Start
### 1. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 2. Run the ETL pipeline
```bash
python main.py --input data/input.csv
```

### 3. Run the tests
```bash
python -m pytest tests/test_etl.py tests/test_azure_iam.py -q
```

## 🔄 ETL Flow
1. **Extract** data from `data/input.csv`
2. **Transform** by handling missing values and duplicates
3. **Load** the cleaned result into SQLite

## ☁️ Optional Azure IAM / Entra ID Starter
This repo now includes a safe local auth helper in `src/azure_iam.py` and a runnable script in `scripts/azure_auth_check.py`.

### Configure environment values
Copy `.env.example` to `.env` and add your local development values:
```env
AZURE_TENANT_ID=your-tenant-id
AZURE_CLIENT_ID=your-app-client-id
AZURE_CLIENT_SECRET=your-client-secret
AZURE_SUBSCRIPTION_ID=your-subscription-id
```

### Run the safe readiness check
```bash
python scripts/azure_auth_check.py
```

### Optional token validation
Only after valid Azure credentials are configured:
```bash
python scripts/azure_auth_check.py --check-token
```

## ✅ Verification
Verified locally with:
- `python main.py --input data/input.csv`
- `python -m pytest tests/test_etl.py tests/test_azure_iam.py -q`

## 🔒 Security Notes
- Do not commit real Azure secrets or production tenant values.
- Prefer least-privilege RBAC assignments.
- Use `.env` only for local development and secret managers for production.

