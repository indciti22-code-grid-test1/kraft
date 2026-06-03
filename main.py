from fastapi import FastAPI
from .portal import get_data

app = FastAPI()

@app.get("/portal")
def portal():
    return get_data()