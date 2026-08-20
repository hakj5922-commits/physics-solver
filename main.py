import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

frontend_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:5500,http://127.0.0.1:5500,http://localhost:3000,http://127.0.0.1:3000",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=frontend_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Calculation(BaseModel):
    formula: str
    distance: float = 0
    time: float = 0
    mass: float = 0
    acceleration: float = 0
    force: float = 0
    velocity_change: float = 0
    work: float = 0


@app.get("/")
def home():
    return {
        "message": "Physics Solver Backend is running!"
    }


@app.post("/calculate")
def calculate(data: Calculation):

    formula = data.formula.lower()

    try:
        # Velocity = Distance / Time
        if formula == "velocity":
            result = data.distance / data.time
            unit = "m/s"

        # Acceleration = Change in velocity / Time
        elif formula == "acceleration":
            result = data.velocity_change / data.time
            unit = "m/s²"

        # Force = Mass × Acceleration
        elif formula == "force":
            result = data.mass * data.acceleration
            unit = "N"

        # Work = Force × Distance
        elif formula == "work":
            result = data.force * data.distance
            unit = "J"

        # Power = Work / Time
        elif formula == "power":
            result = data.work / data.time
            unit = "W"

        else:
            return {
                "error": "Formula not supported"
            }

        return {
            "formula": formula,
            "result": result,
            "unit": unit
        }

    except ZeroDivisionError:
        return {
            "error": "Time cannot be zero"
        }