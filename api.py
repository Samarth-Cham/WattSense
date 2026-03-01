from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/forecast")
def get_forecast():
    df = pd.read_csv("optimized_schedule.csv")
    return JSONResponse(df.to_dict(orient="records"))