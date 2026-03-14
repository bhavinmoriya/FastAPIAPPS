🚀 **FastAPI CGM + Insulin Analysis API (with uv for reproducible environments)**

I recently built a backend service using **FastAPI** that analyzes **Continuous Glucose Monitoring (CGM)** data together with insulin dosing events.

The API can detect glucose alerts, predict near-term glucose values, and generate a visualization dashboard.

I also used **uv** for dependency management to ensure **fast, reproducible environments**, which simplifies local development and container builds.

🔗 **GitHub Repository**
[https://github.com/bhavinmoriya/FastAPIAPPS](https://github.com/bhavinmoriya/FastAPIAPPS)

---

## 🧠 What the API does

• Upload CGM and insulin CSV data
• Merge glucose and insulin timelines
• Detect **HYPO (<70 mg/dL)** and **HYPER (>180 mg/dL)** events
• Predict the next glucose value using a rolling window model
• Generate a glucose dashboard plot

The data must be uploaded to test the API. `temp_cgm.csv` and `temp_insulin.csv` can be used as the test data.

---

# ▶️ Run the Application

### 1️⃣ Clone the repository

```bash
git clone https://github.com/bhavinmoriya/FastAPIAPPS.git
cd FastAPIAPPS
```

### 2️⃣ Install dependencies using uv

```bash
uv sync
```

### 3️⃣ Start the server

```bash
uv run uvicorn GlucosePrediction:app --reload
```

Server will start at:

```
http://localhost:8000
```

Interactive API docs:

```
http://localhost:8000/docs
```

---

# 📡 API Endpoints

### Upload CGM data

```
POST /upload-cgm/
```

Upload a CSV containing glucose measurements.

---

### Upload insulin data

```
POST /upload-insulin/
```

Upload insulin dosing data.

---

### Analyze glucose data

```
GET /analyze/
```

Returns predicted glucose values and analysis results.

---

### Generate glucose visualization

```
GET /plot/
```

Returns a PNG dashboard showing glucose levels with color-coded alerts.

---

## ⚙️ Tech Stack

• Python
• FastAPI
• Polars
• NumPy
• Matplotlib
• uv

---

Working on this project helped deepen my understanding of **API design, biomedical data processing, and reproducible Python environments**.

Feedback and contributions are welcome.

#FastAPI #Python #HealthTech #DataEngineering #APIs #OpenSource

