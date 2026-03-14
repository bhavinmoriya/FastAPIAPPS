Good point — since you’re using **uv** instead of pip, the LinkedIn instructions should reflect that. Here is a **corrected and cleaner post** with `uv` usage.

🚀 **FastAPI CGM + Insulin Analysis API (with uv for reproducible environments)**

I recently built a backend service using **FastAPI** that analyzes **Continuous Glucose Monitoring (CGM)** data together with insulin dosing events.

The API can detect glucose alerts, predict near-term glucose values, and generate a visualization dashboard.

I also used **uv** for dependency management to ensure **fast, reproducible environments**, which simplifies local development and container builds.

🔗 **GitHub Repository**
[https://github.com/bhavinmoriya/diabetes-app](https://github.com/bhavinmoriya/diabetes-app)

---

## 🧠 What the API does

• Upload CGM and insulin CSV data
• Merge glucose and insulin timelines
• Detect **HYPO (<70 mg/dL)** and **HYPER (>180 mg/dL)** events
• Predict the next glucose value using a rolling window model
• Generate a glucose dashboard plot

If no data is uploaded, the API automatically **generates simulated CGM data**, so the endpoints can still be tested.

---

# ▶️ Run the Application

### 1️⃣ Clone the repository

```bash
git clone https://github.com/bhavinmoriya/diabetes-app.git
cd diabetes-app
```

### 2️⃣ Install dependencies using uv

```bash
uv sync
```

### 3️⃣ Start the server

```bash
uv run uvicorn main:app --reload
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

Small LinkedIn tip: posts with **clear “How to run” instructions + GitHub link** often get **much higher engagement from engineers** because they can try the project immediately.
