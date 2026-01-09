import os
import pandas as pd
from fastapi import FastAPI, HTTPException
import uvicorn

from scoring_engine import ScoringEngine   # ✅ NEW

app = FastAPI(
    title="Theta Dynamics – MindEase AI System",
    description="AI-driven system focused on reducing exam anxiety.",
    version="1.0"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "student_history.csv")

def get_processed_data(student_id: int):
    if not os.path.exists(DATA_PATH):
        return None

    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip()

    numeric_cols = ['score', 'time_spent', 'active', 'mistakes_repeated']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

    return df[df['student_id'] == student_id]

# ================================
# CORE DASHBOARD
# ================================

@app.get("/dashboard/{student_id}", tags=["Core Dashboard"])
async def get_dashboard(student_id: int):
    df = get_processed_data(student_id)

    if df is None or df.empty:
        raise HTTPException(status_code=404, detail="Student ID not found.")

    # Micro-goals (unchanged)
    goals = [
        {"task": "Review 3 formulas from last session", "duration": "15 mins"},
        {"task": "Solve 2 medium questions (no timer)", "duration": "20 mins"}
    ]

    # ✅ CENTRALIZED SCORING
    confidence = ScoringEngine.calculate_confidence_score(df)
    anxiety = ScoringEngine.detect_anxiety_level(df)

    # Encouragement (explainable)
    if anxiety.startswith("High"):
        msg = "You're handling a lot. Slow progress is still progress."
        reason = "Repeated mistakes detected on recent topics."
    elif anxiety.startswith("Moderate"):
        msg = "Consistency matters more than speed. You're on track."
        reason = "Effort dipped slightly compared to your average."
    else:
        msg = "Your preparation is steady. Keep trusting the process."
        reason = "Stable effort and manageable mistakes."

    return {
        "confidence_score": confidence,
        "anxiety_level": anxiety,
        "daily_goals": goals,
        "encouragement": msg,
        "explanation": reason,
        "streak": int(df['active'].tail(5).sum())
    }

# ================================
# HEALTH CHECK
# ================================
@app.get("/health", tags=["System"])
def health_check():
    return {"status": "running", "message": "MindEase backend active"}

# ================================
# SERVER START
# ================================
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
