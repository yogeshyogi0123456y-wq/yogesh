from fastapi import FastAPI

app = FastAPI(title="KodNestCareers AI Service")

@app.get("/health")
def health():
    return {"status": "ok"}