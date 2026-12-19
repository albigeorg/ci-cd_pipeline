# Django Starter

Minimal Django project for the CI/CD GitHub Actions exercise.

Requires Python 3.12 or newer.

```bash
python -m pip install -r requirements.txt
python manage.py check
python manage.py test
```

The project uses SQLite and exposes a health endpoint at `/api/health/`.

Add your workflow at `.github/workflows/ci.yml`.
