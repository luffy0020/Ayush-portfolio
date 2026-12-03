# Campus Projects Portfolio

Five university-focused Python Flask MVP projects plus a modern responsive portfolio.

## Projects
1. University ERP Lite — student records, attendance and fee entries.
2. UniMate — searchable university FAQ assistant (local knowledge-base prototype).
3. ExamPro — MCQ test with automatic scoring.
4. PlacementHub — student profiles and eligibility matching.
5. Campus Lost & Found — report, search and claim items.

## Run on Windows
Open a project folder in VS Code terminal:
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

Open `portfolio/index.html` to view your portfolio. Edit the contact details and personal introduction before publishing.

These are educational MVPs, not production-ready university systems. Add authentication, role permissions, CSRF protection, input validation, secure secrets, backups and tests before real deployment. Use fictional data only.


## Visual theme
The portfolio and all five project interfaces use a consistent premium black-and-gold theme. The portfolio header toggle switches to a warm ivory-and-gold variant.


## Portfolio demo login
Username: `guest`  
Password: `guest123`  
These are public demo credentials for the front-end portfolio gate only. This is not secure authentication and must not protect private data or production systems.
