from api.src.feature_builder import build_match_features
import pandas as pd
import numpy as np
from api.config.settings import *

def predict_single_map(team, opponent, map_name, df, model, scaler):
    
    # features = build_match_features(team, opponent, map_name, df)

    # X = pd.DataFrame([features])
    
    # X_scaled = scaler.transform(X[SCALE_FEATURES])

    # X_final = np.hstack([
    #     X_scaled,
    #     X[NOSCALE_FEATURES].values
    # ])

    # win_prob = model.predict_proba(X_final)[0][1]
    features_ab = build_match_features(team, opponent, map_name, df)
    X_ab = pd.DataFrame([features_ab])

    X_ab_scaled = scaler.transform(X_ab[SCALE_FEATURES])
    X_ab_final = np.hstack([
        X_ab_scaled,
        X_ab[NOSCALE_FEATURES].values
    ])

    p_ab = model.predict_proba(X_ab_final)[0][1]

    features_ba = build_match_features(opponent, team, map_name, df)
    X_ba = pd.DataFrame([features_ba])

    X_ba_scaled = scaler.transform(X_ba[SCALE_FEATURES])
    X_ba_final = np.hstack([
        X_ba_scaled,
        X_ba[NOSCALE_FEATURES].values
    ])

    p_ba = model.predict_proba(X_ba_final)[0][1]

    # ---------- Force symmetry ----------
    win_prob = (p_ab + (1 - p_ba)) / 2

    return win_prob