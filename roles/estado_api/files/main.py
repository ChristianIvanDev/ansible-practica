import os

from fastapi import FastAPI

app = FastAPI()


@app.get("/salud")
def salud():
    return {"estado": "ok", "mensaje": os.environ.get("MENSAJE", "")}
