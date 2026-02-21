from fastapi import FastAPI, HTTPException
from api.schemas import *
from api.src.data_loader import load_model,load_data
from api.src.predictors import predict_single_map

app = FastAPI(title="Valorant Win Predictor")

df = load_data("api/data/processed/matches_fe.csv")

model, scaler = load_model(
    "api/models/xgb_model.pkl",
    "api/models/scaler.pkl"
)

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):

    if req.team_a == req.team_b:
        raise HTTPException(
            status_code=400,
            detail="Team A and Team B must be different"
        )

    results = []

    for map_name in req.maps:
        prob_a = predict_single_map(
            team=req.team_a,
            opponent=req.team_b,
            map_name=map_name,
            df=df,
            model=model,
            scaler=scaler
        )

        results.append({
            "map": map_name,
            "team_a_prob": round(prob_a, 4),
            "team_b_prob": round(1 - prob_a, 4)
        })

    return {"results": results}