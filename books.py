from fastapi import FastAPI

app = FastAPI()

@app.get("/firstAPI")
async def firstapi():
    return {"message":"Hello Chandana"}