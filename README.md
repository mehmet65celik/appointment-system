# Scissors & Comb — Smart Appointment Management System (RandevuBudur)

Web-based appointment management system developed incrementally for the **Software Development Methodologies** semester project.

## Team
* **Kaan Ozdemir** (`@keanozdemir`) — Scrum Master (initial), Backend & DevOps
* **Mehmet Celik** (`@mehmet65celik`) — Product Owner (initial), Frontend, QA & UX

## Project Links
* **Repository:** https://github.com/mehmet65celik/appointment-system
* **Issue Board:** https://github.com/users/mehmet65celik/projects/2
* **Living Project Report:** [`docs/report.md`](docs/report.md)

## Quick Start (Sprint 0 Skeleton)

### Prerequisites
* Python 3.10 or higher (uses Python standard library only — no external packages required).

### 1. Clone the repository
```bash
git clone [https://github.com/mehmet65celik/appointment-system.git](https://github.com/mehmet65celik/appointment-system.git)
cd appointment-system
```

### 2. Run automated tests
```bash
python -m unittest discover -s tests -v
```

### 3. Run the application locally
```bash
python -m src.app
```
Then open your browser at:
* **Home / Overview:** `http://localhost:8000/`
* **Health Check (JSON):** `http://localhost:8000/health`
* **Available Services (JSON):** `http://localhost:8000/api/services`

## Repository Structure
* `docs/report.md` — Living project report following Course Template Sections A–I
* `src/` — Minimal running application and booking domain logic
* `tests/` — Automated unit tests verifying conflict-free booking rules
* `.github/workflows/ci.yml` — Continuous Integration workflow running tests on every PR and push to `main`

## Security Note
No credentials, API keys, or real customer personal data are stored in this repository. All test data is synthetic.
