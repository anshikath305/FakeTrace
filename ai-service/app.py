from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FakeTrace AI service running"}
