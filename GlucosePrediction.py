from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from typing import Optional
import polars as pl
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import io
import os

app = FastAPI()

# Constants
HYPO_THRESHOLD = 70
HYPER_THRESHOLD = 180
DEFAULT_GLUCOSE_MEAN = 120
DEFAULT_GLUCOSE_STD = 20

def load_cgm_data(file_path: Optional[str] = None) -> pl.DataFrame:
    if file_path:
        try:
            return pl.read_csv(file_path, try_parse_dates=True)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Error loading CGM data: {e}")
    else:
        timestamps = [datetime.now() - timedelta(minutes=5*i) for i in range(288)][::-1]
        glucose = np.random.normal(loc=DEFAULT_GLUCOSE_MEAN, scale=DEFAULT_GLUCOSE_STD, size=288)
        return pl.DataFrame({
            'timestamp': timestamps,
            'glucose_mg_dl': glucose
        })

def load_insulin_data(file_path: Optional[str] = None) -> pl.DataFrame:
    if file_path:
        try:
            return pl.read_csv(file_path, try_parse_dates=True)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Error loading insulin data: {e}")
    else:
        timestamps = [datetime.now() - timedelta(hours=i) for i in range(24)][::-1]
        insulin_units = np.random.choice([0, 1, 2, 3], size=24)
        return pl.DataFrame({
            'timestamp': timestamps,
            'insulin_units': insulin_units
        })

def merge_data(cgm_df: pl.DataFrame, insulin_df: pl.DataFrame) -> pl.DataFrame:
    merged = cgm_df.join_asof(insulin_df, on='timestamp', strategy='backward')
    return merged.with_columns([
        pl.col("insulin_units").fill_null(0)
    ])

def generate_alerts(df: pl.DataFrame, hypo_threshold: int = HYPO_THRESHOLD, hyper_threshold: int = HYPER_THRESHOLD) -> pl.DataFrame:
    return df.with_columns([
        pl.when(pl.col('glucose_mg_dl') < hypo_threshold).then(pl.lit('HYPO'))
          .when(pl.col('glucose_mg_dl') > hyper_threshold).then(pl.lit('HYPER'))
          .otherwise(pl.lit('NORMAL')).alias('alert')
    ])

def predict_next_glucose(df: pl.DataFrame, window: int = 5) -> float:
    y = df['glucose_mg_dl'].to_numpy()
    if len(y) < window:
        return y[-1]
    rolling_avg = np.convolve(y, np.ones(window)/window, mode='valid')
    return rolling_avg[-1]

def plot_glucose(df: pl.DataFrame) -> io.BytesIO:
    df_pd = df.to_pandas()
    colors = np.where(df_pd['alert']=='HYPO', 'red',
                     np.where(df_pd['alert']=='HYPER', 'orange', 'green'))

    plt.figure(figsize=(12,6))
    plt.plot(df_pd['timestamp'], df_pd['glucose_mg_dl'], label='Glucose (mg/dL)')
    plt.scatter(df_pd['timestamp'], df_pd['glucose_mg_dl'], c=colors, label='Alerts')
    plt.xlabel('Time')
    plt.ylabel('Glucose (mg/dL)')
    plt.title('CGM + Insulin Dashboard (Polars Version)')
    plt.legend()

    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    plt.close()
    return buf

@app.post("/upload-cgm/")
async def upload_cgm(file: UploadFile = File(None)):
    try:
        contents = await file.read()
        with open("temp_cgm.csv", "wb") as f:
            f.write(contents)
        return {"filename": file.filename}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error uploading file: {e}")

@app.post("/upload-insulin/")
async def upload_insulin(file: UploadFile = File(None)):
    try:
        contents = await file.read()
        with open("temp_insulin.csv", "wb") as f:
            f.write(contents)
        return {"filename": file.filename}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error uploading file: {e}")

@app.get("/analyze/")
async def analyze(cgm_file: Optional[str] = None, insulin_file: Optional[str] = None):
    cgm = load_cgm_data(cgm_file)
    insulin = load_insulin_data(insulin_file)
    merged = merge_data(cgm, insulin)
    merged = generate_alerts(merged)
    next_glucose = predict_next_glucose(merged)
    plot = plot_glucose(merged)

    return {
        "predicted_glucose": next_glucose,
        "plot": "plot.png"
    }

# @app.get("/plot/")
# async def get_plot(cgm_file: Optional[str] = None, insulin_file: Optional[str] = None):
#     cgm = load_cgm_data(cgm_file)
#     insulin = load_insulin_data(insulin_file)
#     merged = merge_data(cgm, insulin)
#     merged = generate_alerts(merged)
#     plot = plot_glucose(merged)
# 
#     return FileResponse(plot, media_type="image/png", filename="plot.png")

from fastapi.responses import StreamingResponse

@app.get("/plot/")
async def get_plot(cgm_file: Optional[str] = None, insulin_file: Optional[str] = None):
    cgm = load_cgm_data(cgm_file)
    insulin = load_insulin_data(insulin_file)
    merged = merge_data(cgm, insulin)
    merged = generate_alerts(merged)
    plot = plot_glucose(merged)

    return StreamingResponse(plot, media_type="image/png")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
