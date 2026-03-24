# AI RAG Assistant

- Language: Python
- Database: PostgreSQL + pgvector

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
```
