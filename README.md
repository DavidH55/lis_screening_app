# LIS Screening App
A simple Flask + SQLite web application for entering and viewing user details.  
Built as part of a screening exercise for Ohio Legislative Information Systems.

---

## Features
- **Form fields**: Name (required), Age, Title (required), Hometown
- **Validation**: Required field checks for Name and Title, numeric check for Age
- **Confirmation page**: Displays the submitted entry and a table of all previous entries
- **Composite primary key**: Uses `name` + `createdAt` to uniquely identify entries
- **Basic CSS styling** for a clean, readable layout

---

## Requirements
- Python 3.11+  
- `pip` (Python package installer)

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/DavidH55/lis_screening_app.git
cd lis_screening_app
```

### 2. Create a virtual environment
```bash
python -m venv .venv
```

### 3. Activate the virtual environment
- **Windows (PowerShell)**:
```bash
.venv\Scripts\Activate
```
- **macOS/Linux**:
```bash
source .venv/bin/activate
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

---

## Running the Application
1. Start the Flask development server:
```bash
python app.py
```
2. Open your browser and navigate to:
```
http://127.0.0.1:5000/
```

---

## Usage
1. Fill out the form with the required fields (**Name**, **Title**) and optional fields (**Age**, **Hometown**).
2. Click **Submit**.
3. View your submitted entry on the confirmation page.
4. See a table of all previous entries.
5. Use the **Submit Another** button to return to the form.

---

## Notes
- This app is for demonstration purposes only. It uses an in-project SQLite database (`app.db`) for simplicity and should not be used in a production evironment without modifications.
- All dependencies are listed in `requirements.txt` for reproducibility.

---