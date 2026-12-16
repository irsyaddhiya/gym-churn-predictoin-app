from datetime import date
from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Gym Member Churn Prediction API")

# Izinkan akses dari Frontend Vue.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_PATH = Path(__file__).parent / "gym_churn_model.joblib"
model = joblib.load(MODEL_PATH)


class MemberInput(BaseModel):
    name: str = "Anggota Gym"
    age: float
    gender: str
    membership_type: str
    join_date: date
    last_visit_date: date
    favorite_exercise: str
    avg_workout_duration_min: int
    avg_calories_burned: float
    total_weight_lifted_kg: float
    visits_per_month: float


def get_risk_category(prob: float) -> str:
    if prob >= 0.70:
        return "Tinggi"
    if prob >= 0.40:
        return "Sedang"
    return "Rendah"


def detect_triggers(data: MemberInput, days_since_last_visit: int) -> list[str]:
    triggers = []
    if data.visits_per_month < 8:
        triggers.append(f"Visits_Per_Month rendah ({data.visits_per_month}x/bulan)")
    if days_since_last_visit > 30:
        triggers.append(f"Jarak Last_Visit_Date lama ({days_since_last_visit} hari)")
    if data.avg_workout_duration_min < 45:
        triggers.append(f"Durasi latihan singkat ({data.avg_workout_duration_min} menit)")
    if not triggers:
        triggers.append("Aktivitas latihan relatif stabil")
    return triggers


@app.get("/")
def root():
    return {"status": "API Gym Churn Prediction berjalan"}


@app.post("/api/predict-churn")
def predict_churn(member: MemberInput):
    today = date.today()
    if member.last_visit_date < member.join_date:
        raise HTTPException(
            status_code=400,
            detail="Last_Visit_Date tidak boleh lebih awal dari Join_Date.",
        )

    membership_duration_days = max((today - member.join_date).days, 0)
    days_since_last_visit = max((today - member.last_visit_date).days, 0)

    # Susun DataFrame sesuai kolom fitur saat training di Colab
    input_df = pd.DataFrame([{
        "Age": member.age,
        "Gender": member.gender,
        "Membership_Type": member.membership_type,
        "Favorite_Exercise": member.favorite_exercise,
        "Avg_Workout_Duration_Min": member.avg_workout_duration_min,
        "Avg_Calories_Burned": member.avg_calories_burned,
        "Total_Weight_Lifted_kg": member.total_weight_lifted_kg,
        "Visits_Per_Month": member.visits_per_month,
        "Membership_Duration_Days": membership_duration_days,
        "Days_Since_Last_Visit": days_since_last_visit,
    }])

    churn_prob = float(model.predict_proba(input_df)[0][1])
    risk_category = get_risk_category(churn_prob)
    triggers = detect_triggers(member, days_since_last_visit)

    return {
        "name": member.name,
        "churn_probability": round(churn_prob, 4),
        "churn_percentage": round(churn_prob * 100, 1),
        "risk_category": risk_category,
        "days_since_last_visit": days_since_last_visit,
        "membership_duration_days": membership_duration_days,
        "triggers": triggers,
    }