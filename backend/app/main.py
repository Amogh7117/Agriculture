from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Smart Agri AI Backend Running"}

@app.get("/api/health")
def health():
    return {
        "status": "healthy",
        "message": "Backend is running"
    }