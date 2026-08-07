# LegalTech Automated Contract Parsing & Risk Extraction Engine

This is a Django-based backend engine designed to parse PDF contracts (like NDAs or MSAs), extract raw text while preserving structure, and use Natural Language Processing (NLP) to flag high-risk legal clauses (e.g., unlimited liability, indemnification).

## Tech Stack
*   **Backend Framework**: Python, Django, Django REST Framework (DRF)
*   **Database**: PostgreSQL
*   **Document Processing**: PyMuPDF (Fitz)
*   **NLP Engine**: spaCy (Python)

## Setup Instructions

### Prerequisites
1.  Python 3.10+
2.  PostgreSQL installed and running.

### 1. Database Setup
Create a PostgreSQL database and user for this project.

```sql
CREATE DATABASE legaltech_db;
CREATE USER legaltech_user WITH PASSWORD 'legaltech_pass';
ALTER ROLE legaltech_user SET client_encoding TO 'utf8';
ALTER ROLE legaltech_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE legaltech_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE legaltech_db TO legaltech_user;
```

Update the database settings in `legaltech_project/settings.py` or set the following environment variables (preferred):
*   `DB_NAME`
*   `DB_USER`
*   `DB_PASSWORD`
*   `DB_HOST`
*   `DB_PORT`

### 2. Environment Setup

Clone the repository and set up a virtual environment:

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Download spaCy NLP Model

The risk extraction engine uses spaCy. You must download the English language model before running the application:

```bash
python -m spacy download en_core_web_sm
```

### 4. Apply Migrations and Create Superuser

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 5. Run the Application

```bash
python manage.py runserver
```

You can now access the Django Admin panel at `http://127.0.0.1:8000/admin/` and the API endpoints.

## Core Features
-   **PDF Ingestion API**: Secure API endpoint accepting multipart/form-data.
-   **Text Extraction**: Cleans extracted text by fixing broken line breaks and preserving structure.
-   **NLP Risk Scoring**: Uses spaCy to isolate contracting parties, signing dates, "Governing Law" clauses, and flags paragraphs with dangerous legal jargon.
-   **Django Admin Dashboard**: Interface for non-technical users to review uploaded PDFs and their flagged risks.

## CI/CD
This project uses GitHub Actions for continuous integration. On every push to the `main` branch, the pipeline will:
1.  Check code formatting against PEP-8 standards using `flake8`.
2.  Run the test suite using `pytest`.
