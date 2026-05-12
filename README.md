# PemaLoselMaurer_02240353_DSO101_A4 — CI/CD Pipeline

A Flask web application with a complete CI/CD pipeline using GitHub Actions and Render.

## Project Structure

```
project/
│── app.py                      # Flask application
│── test_app.py                 # Unit tests (pytest)
│── requirements.txt            # Python dependencies
│── render.yaml                 # Render deployment config
│── .github/workflows/ci.yml    # GitHub Actions CI/CD pipeline
│── README.md
```

## Application Endpoints

| Route | Description |
|-------|-------------|
| `GET /` | Home — returns a welcome message and status |
| `GET /health` | Health check endpoint |
| `GET /about` | App metadata (name, version, description) |

## Running Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Start the app
python app.py
```

Visit `http://localhost:5000` in your browser.

## Running Tests

```bash
pytest test_app.py -v
```

All tests must pass before the pipeline deploys.

## CI/CD Pipeline

The pipeline is defined in [.github/workflows/ci.yml](.github/workflows/ci.yml) and triggers on every push to `main`.

### Stages

1. **Build** — checks out code and installs Python dependencies via `pip install -r requirements.txt`
2. **Test** — runs the full test suite with `pytest test_app.py -v`
3. **Deploy** — triggers a Render deploy hook (via `RENDER_DEPLOY_HOOK` secret) on successful tests

### Setting Up Auto-Deploy on Render

1. Create a new **Web Service** on [Render](https://render.com) and connect your GitHub repo.
2. Set **Build Command**: `pip install -r requirements.txt`
3. Set **Start Command**: `gunicorn app:app`
4. Copy the **Deploy Hook URL** from Render → Settings → Deploy Hook.
5. Add it as a GitHub secret named `RENDER_DEPLOY_HOOK` in your repo's Settings → Secrets → Actions.

Every push to `main` will now automatically build, test, and deploy.

## Dependencies

| Package | Purpose |
|---------|---------|
| `flask` | Web framework |
| `pytest` | Test runner |
| `gunicorn` | Production WSGI server (used by Render) |
