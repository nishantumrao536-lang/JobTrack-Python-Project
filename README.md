# JobTrack – Python Job Application Management System

A beginner-friendly portfolio project built with Python, Flask, SQLite, HTML, CSS and Bootstrap.

## Features
- Add, view, edit and delete job applications (CRUD).
- Track Applied, Interview, Selected and Rejected statuses.
- Search by company, role or location.
- Filter applications by status.
- Dashboard counts for each status.
- Export application records to CSV.
- Basic automated tests using pytest.

## Requirements
- Python 3.10 or newer
- Internet connection for Bootstrap CDN on first page load

## Run on Windows 11

1. Extract the ZIP file.
2. Open the `JobTrack_Python_Project` folder in VS Code.
3. Open Terminal in VS Code.
4. Create a virtual environment:

   ```bash
   py -m venv venv
   ```

5. Activate it:

   ```bash
   venv\\Scripts\\activate
   ```

6. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

7. Start the application:

   ```bash
   python app.py
   ```

8. Open this address in your browser:

   http://127.0.0.1:5000

The SQLite database `jobtrack.db` is created automatically.

## Run tests

```bash
pytest -v
```

## Suggested GitHub description

JobTrack is a Python Flask web application that helps job seekers manage applications with CRUD operations, SQLite database storage, status tracking, search, filters, CSV export and pytest tests.

## Resume project entry

**JobTrack – Job Application Management System**
- Developed a web-based job application tracker using Python, Flask and SQLite.
- Implemented CRUD operations to manage company, role, application date and status.
- Added search, status filtering, dashboard statistics and CSV export.
- Wrote automated tests using pytest to validate key application features.

## Important
This is a portfolio project and does not automatically apply for jobs or guarantee employment. Add your own screenshots and keep improving the project before presenting it to employers.
