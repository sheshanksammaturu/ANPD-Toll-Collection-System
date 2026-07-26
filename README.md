# ANPD Toll Collection System

A Django-based Automatic Number Plate Detection (ANPD) and toll collection system using OpenCV and Tesseract OCR.

## Features
- Upload vehicle images through a Django web interface
- Detect number plates using OpenCV image processing
- Extract registration numbers using Tesseract OCR
- Validate vehicles against registered vehicle accounts
- Check account balance
- Deduct a fixed toll amount
- Record toll transactions
- Manage vehicle accounts and transactions through Django Admin

## Technology Stack
- Python
- Django
- OpenCV
- NumPy
- Tesseract OCR
- HTML/CSS
- SQLite (development database)

## Project Flow
Vehicle Image → OpenCV Preprocessing → Plate Detection → Tesseract OCR → VehicleAccount Lookup → Balance Validation → Toll Deduction → TollTransaction

## Setup

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

### 3. Install Tesseract OCR

Install Tesseract OCR on Windows and confirm the executable exists at:

`C:\Program Files\Tesseract-OCR\tesseract.exe`

If your installation is elsewhere, update `TESSERACT_CMD` in `TollGateApp/plate_detection.py`.

### 4. Run migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 5. Create an admin account

```powershell
python manage.py createsuperuser
```

### 6. Start the server

```powershell
python manage.py runserver
```

Open the application at:

`http://127.0.0.1:8000/`

Admin:

`http://127.0.0.1:8000/admin/`

## Test Scenario

Add a `VehicleAccount` from Django Admin, for example:

- Vehicle number: `AP39AB1234`
- Balance: `100`

Upload an image containing the same number plate. The system will detect the plate, find the account, deduct the toll amount, and create a transaction.

## Important

Do not upload `venv/`, `db.sqlite3`, `.env`, `__pycache__/`, or real secrets to GitHub.
