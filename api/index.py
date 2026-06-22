from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from Vercel Python Serverless API!"}

@app.get("/api/health")
def health():
    return {"status": "healthy", "platform": "vercel"}
