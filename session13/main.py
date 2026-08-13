from fastapi import FastAPI, Depends
from routers import router
app = FastAPI()
app.include_router(router)
@app.get("/")
def home():
    return {
        "message": " API chay"
    }

