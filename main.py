from fastapi import FastAPI
from backend.api.schedule import generate  # make sure this exists and matches your project

app = FastAPI()

# Mount your generate route
app.include_router(generate.router, prefix="/api/schedule")

