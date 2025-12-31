# CloudBiz Orders API

CloudBiz is a tiny FastAPI demo for creating and listing orders, aimed at showcasing a clean API surface.

## Quickstart
### Prerequisites
- Python 3.11+

### Run locally
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://localhost:8000/docs`.

### Run with Docker (optional)
```bash
docker build -t cloudbizapp .
docker run -p 8000:8000 cloudbizapp
```

## Tests
```bash
python -m unittest discover -s tests
```
