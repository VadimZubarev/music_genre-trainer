from fastapi import FastAPI

app = FastAPI(
    title="Music Genre Trainer",
    description="API for organizing music by genres, artists and tracks",
    version="1.0.0",
)

@app.get("/health")
async def health_check():
    return {"status": "ok"}