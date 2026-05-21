from fastapi import FastAPI

app = FastAPI(title="Eyeson Room Flow Explorer")

@app.get("/")
def home():
    return {
        "message": "Eyeson Room Flow Explorer API is running",
        "status": "ok",
    }