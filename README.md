# 🩺 SymptomPredict AI: AI-Based Disease Prediction System

SymptomPredict AI is a professional, full-stack diagnostic support web application designed to assist medical practitioners, students, and patients by predicting potential health conditions based on structured symptom profiling. 

The system utilizes an ensemble of **five Machine Learning classifiers** to run real-time inference on demographics and multi-dimensional symptom inputs, generates dynamic clinical PDF reports asynchronously, and logs patient history securely.

---

## 🌟 Key Features

### 🧠 Advanced ML Inference Pipeline
- **Ensemble of Classifiers:** Support for **Random Forest**, **XGBoost**, **Decision Tree**, **Logistic Regression**, and **Naive Bayes** models.
- **Lazy Loading & Caching:** Models are serialized (`.pkl` via `joblib`) and lazy-loaded into memory upon the first prediction request to optimize startup memory and response latency.
- **Probability Ranking:** Returns top-5 potential diagnoses with individual confidence/probability scores.

### 🩹 Multi-Dimensional Symptom Profiling
- Extends beyond simple binary symptom presence flags.
- Configurable **Severity Levels** (None, Mild, Moderate, Severe).
- Custom categorical symptom **Details** (e.g., sharp pain, intermittent burning).
- Precise anatomical **Locations** (e.g., chest, abdomen, left leg) mapped using trained categorical string encoders.

### 📄 Asynchronous PDF Clinical Reports
- Generates professional medical diagnostic reports using `ReportLab`.
- Dispatched via FastAPI `BackgroundTasks` to prevent HTTP request blocking.
- Includes specialist matchmaking recommendations (e.g., Cardiologist, Neurologist), risk stratification flags (Emergency vs. Non-Emergency), and safety disclaimers.

### 🔒 Secure Authentication & History Tracking
- **JWT-Based Authentication:** Standard `python-jose` JSON Web Tokens for authentication.
- **Password Salting:** Secured with `passlib` and `bcrypt` hashing.
- **Session Profiles:** Local persistence in React `AuthContext` to store session state.
- **Log Tracking:** Authenticated users can view up to 50 entries of their diagnostic history.

### 🎨 Premium User Interface
- **Vite + React SPA:** Ultra-fast page reloads and state management.
- **Glassmorphism Design:** Harmonic teal/slate color palettes, clean borders, and responsive grid layouts.
- **Fluid Micro-Animations:** SVG-based medical illustrations and smooth visual transitions (`fade-in-up`, `slide-down`).

---

## 🏗️ System Architecture

SymptomPredict AI is designed as a modular, three-tier web application:

```mermaid
graph TD
    A[React 19 Frontend - Vite] <-->|HTTP REST / Axios| B[FastAPI Backend - Uvicorn]
    B <-->|SQLAlchemy ORM| C[SQLite Database - diagnosisai.db]
    B -->|Model Inference| D[ML Artifact Cache - Joblib]
    B -->|Async Generation| E[PDF Reports - ReportLab]
    D -.->|Lazy Loads| F[Pre-trained PKL Models]
```

1. **Presentation Layer (Frontend):** 
   - A single-page application (SPA) built using **React 19** and **Vite**. 
   - Uses `react-router-dom` for application routing and `Axios` for RESTful communication with the API.
2. **Application Layer (Backend):**
   - Built with **FastAPI** running on a **Uvicorn** ASGI server. 
   - Serves schema-validated JSON endpoints using **Pydantic** models.
   - Manages asynchronous tasks (PDF compilation) using built-in background task handlers.
3. **Data & Artifacts Layer:**
   - **Relational Storage:** SQLite database (`diagnosisai.db`) accessed via **SQLAlchemy ORM** containing tables for `User`, `Prediction`, and `Report`.
   - **Machine Learning Registry:** Five pre-trained model binaries (`.pkl`) and schema definitions (`.json`) stored on disk under `saved_artifacts/`.

---

## 📂 Project Structure

```text
disease_predictor_backup/
├── backend/                       # FastAPI Backend
│   ├── app/
│   │   ├── config.py              # App settings, environment paths
│   │   ├── database.py            # SQLite connection, SessionLocal, init_db
│   │   └── main.py                # App entry point, CORS, routers initialization
│   ├── auth/
│   │   └── auth.py                # Password hashing, JWT token create/decode, current_user dependency
│   ├── ml/
│   │   ├── loader.py              # ML model registry, encoder loading, metadata cache
│   │   ├── preprocessing.py       # Symptom dict to 214-dimensional float feature vector converter
│   │   └── inference.py           # Classifier execution, top-K extraction, specialist matching
│   ├── models/
│   │   └── db_models.py           # SQLAlchemy User, Prediction, and Report models
│   ├── reports/
│   │   └── report_service.py      # PDF layout generator utilizing ReportLab Flowables
│   ├── routes/
│   │   ├── auth.py                # /api/auth/register, /login, /me endpoints
│   │   ├── predict.py             # /api/schema, /predict, /predictions history endpoints
│   │   └── report.py              # /api/reports/generate, /status, /download endpoints
│   ├── saved_artifacts/           # Serialized Scikit-Learn/XGBoost models & metadata
│   │   ├── random_forest.pkl      # Heavyweight random forest model (~117MB)
│   │   ├── xgboost.pkl            # XGBoost classifier model (~7.9MB)
│   │   ├── naive_bayes.pkl        # Gaussian Naive Bayes model (~195KB)
│   │   ├── decision_tree.pkl      # Decision Tree classifier (~182KB)
│   │   ├── logistic_regression.pkl# Logistic Regression classifier (~101KB)
│   │   ├── label_encoder.pkl      # Categorical class-to-disease encoder
│   │   ├── string_encoders.pkl    # Symptom location & detail string encoders
│   │   ├── symptom_schema.json    # Dictionary of available symptom flags and constraints
│   │   └── disease_metadata.json  # Specialist lookup and risk classification
│   ├── requirements.txt           # Python backend dependencies
│   └── diagnosisai.db             # Local SQLite database (auto-generated)
│
├── frontend/                      # React 19 Frontend
│   ├── public/                    # Static assets
│   ├── src/
│   │   ├── components/            # UI components (Navbar, Auth Pages, Login Modal)
│   │   │   ├── DiagnosePage.jsx   # Core interface with symptom workspace and results
│   │   │   ├── HistoryPage.jsx    # Displays historic diagnostics logs
│   │   │   └── AuthPages.css      # Shared authentication styles
│   │   ├── api.js                 # Axios API request interceptors & clients
│   │   ├── App.jsx                # Router, Auth Provider mounting, and Protected Routes
│   │   ├── AuthContext.jsx        # Context for login, register, and logout operations
│   │   ├── index.css              # Custom styling framework & CSS variables
│   │   └── main.jsx               # React virtual DOM entry point
│   ├── package.json               # Frontend dependencies & scripts
│   └── vite.config.js             # Vite configuration
│
└── create_ppt.py                  # Python-pptx generator for academic project reports
```

---

## 🧪 Machine Learning Pipeline

### 1. Data Engineering & Shape
- **Dataset Scope:** Covers **55 distinct disease classes** and **80 base symptoms**.
- **Engineered Features:** Preprocessing outputs a **214-dimensional float vector** comprising:
  - Patient demographics (Age, Gender).
  - Presence flags (`{symptom}_present`).
  - Severity weights (`{symptom}_severity`).
  - Categorical encoders (`{symptom}_detail`, `{symptom}_location`).

### 2. Model Performance
- **Random Forest:** Achieves the highest baseline classification accuracy (~98%) across the 55 clinical conditions.
- **Robust Verification:** Validated using `scikit-learn` metrics to ensure balanced precision, recall, and F1-scores.

### 3. Preprocessing Logic (Excerpt)
Located in [preprocessing.py](file:///c:/Users/chunk/Desktop/Viv/disease_predictor_backup/backend/ml/preprocessing.py):
```python
# Encodes categorical details/locations safely, defaulting to 0 for unseen tokens
def _safe_encode(encoder, value: str) -> int:
    if value is None:
        return 0
    try:
        return int(encoder.transform([value])[0])
    except (ValueError, KeyError):
        return 0
```

---

## ⚙️ Installation & Running Locally

### Backend Setup

1. **Navigate to the Backend Directory:**
   ```bash
   cd backend
   ```

2. **Create a Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # On Windows: .\venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the FastAPI Server:**
   ```bash
   uvicorn app.main:app --reload
   ```
   *The backend will boot up at `http://localhost:8000`. You can explore the Interactive API documentation at `http://localhost:8000/docs`.*

---

### Frontend Setup

1. **Navigate to the Frontend Directory:**
   ```bash
   cd ../frontend
   ```

2. **Install Node Modules:**
   ```bash
   npm install
   ```

3. **Run the Development Server:**
   ```bash
   npm run dev
   ```
   *The frontend application will spin up at `http://localhost:5173`.*

---

## 📊 Project Presentation (PPTX Script)

The repository includes a helper script, `create_ppt.py`, which leverages `python-pptx` to compile a professional **16-slide presentation deck** aligned with standard computer science academic guidelines. 

To compile the presentation:
1. Install `python-pptx`: `pip install python-pptx`
2. Run the script: `python create_ppt.py`
3. The generated presentation `Disease_Prediction_MiniProject_PPT.pptx` will be exported.

---

## 🛡️ Disclaimer

This software is an AI-powered diagnostic support tool designed for educational, research, and general informational purposes. **It does not constitute professional medical advice, diagnosis, treatment, or prescription.** Always seek the direct guidance of a qualified medical practitioner for any clinical decisions.
