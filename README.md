# CodeSphere

**AI-Driven Online Code Judge Platform**

CodeSphere is an educational online coding platform designed to help teachers create programming problems and assessments while allowing students to write, submit, and evaluate their code.

The platform combines automated code execution with AI-assisted code review. Teachers retain final authority over submission evaluation.

## Project Objectives

- Provide an online environment for programming practice and assessment.
- Allow teachers to create and manage coding problems.
- Enable students to write and submit code.
- Automatically evaluate submissions using test cases.
- Use AI to review code quality, correctness, and potential hardcoding.
- Allow teachers to review AI evaluations and make final decisions.

## Planned Features

- Role-based authentication for teachers, students, and administrators.
- Separate dashboards for each user role.
- Coding problem and assessment management.
- Browser-based code editor.
- Automated code execution and test-case evaluation.
- AI-assisted code review.
- Submission history, scoring, and results.
- Notifications and reporting.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| Database | PostgreSQL |
| Frontend | HTML, CSS, JavaScript |
| Code execution | Planned execution engine |
| AI review | Planned AI integration |
| Containerization | Docker |
| Automated testing | Pytest, pytest-django |
| CI/CD | GitHub Actions |
| Version control | Git and GitHub |

## Project Structure

```text
CodeSphere/
│
├── backend/
│   ├── accounts/
│   ├── teacher/
│   ├── student/
│   ├── administrator/
│   ├── problems/
│   ├── assessments/
│   ├── submissions/
│   ├── judge/
│   ├── ai_review/
│   └── notifications/
│
├── templates/
│   ├── base/
│   ├── accounts/
│   ├── teacher/
│   ├── student/
│   └── administrator/
│
├── static/
│   ├── shared/
│   ├── teacher/
│   ├── student/
│   └── administrator/
│
├── tests/
│   ├── backend/
│   ├── frontend/
│   ├── integration/
│   └── security/
│
├── config/
├── .github/
│   └── workflows/
├── docker-compose.yml
├── manage.py
├── requirements.txt
├── requirements-dev.txt
└── pytest.ini
```

## Installation and Setup

### Prerequisites

- Python 3.14
- Docker Desktop
- Git
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/kanwal-naeem/CodeSphere.git
cd CodeSphere
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv codesphere
.\codesphere\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements-dev.txt
```

### 4. Configure environment variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Update `.env` with your local database credentials.

### 5. Start PostgreSQL

```powershell
docker compose up -d
```

### 6. Apply database migrations

```powershell
python manage.py migrate
```

### 7. Create an administrator account

```powershell
python manage.py createsuperuser
```

### 8. Run the development server

```powershell
python manage.py runserver
```

Open:

http://127.0.0.1:8000/

## Testing

Run automated tests:

```powershell
pytest
```

Check Django configuration:

```powershell
python manage.py check
```

Check migration consistency:

```powershell
python manage.py makemigrations --check --dry-run
```

## Continuous Integration

CodeSphere uses GitHub Actions to automatically:

- Install project dependencies.
- Run Django system checks.
- Verify migration consistency.
- Execute automated tests.

The workflow is located at:

`.github/workflows/ci.yml`

## Git Branching Strategy

The project uses feature branches to keep development organized.

| Branch | Purpose |
|---|---|
| `main` | Stable project code |
| `feature/project-foundation` | Project setup and architecture |
| `feature/teacher-dashboard` | Teacher dashboard development |
| `feature/student-dashboard` | Student dashboard development |
| `feature/administrator` | Administrator dashboard development |

Changes should be pushed through feature branches and merged into `main` using Pull Requests.

## Project Status

**Current phase:** Phase 1 – Project Foundation and Architecture.

The Django project structure, database configuration, initial data models, migrations, testing setup, and GitHub Actions CI workflow have been established.

Authentication, dashboards, code execution, and AI integration are planned development components.

## Team

Developed as a two-member academic project for AI-Driven Software Development.

## License

This project is developed for academic and educational purposes.