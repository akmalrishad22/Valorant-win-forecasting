import pandas as pd
import joblib
from xgboost import XGBClassifier
from api.src.preprocessing import scale_features
from api.config.settings import *

def main():
    df = pd.read_csv("api/data/processed/matches_fe.csv")
    df[FEATURES] = df[FEATURES].fillna(0)

    split = int(len(df) * 0.8)
    train_df = df.iloc[:split]
    test_df = df.iloc[split:]

    X_train, X_test, scaler = scale_features(train_df, test_df, SCALE_FEATURES,NOSCALE_FEATURES)

    model = XGBClassifier(
        colsample_bytree= 1, 
        learning_rate= 0.01, 
        max_depth= 7, 
        n_estimators= 500, 
        subsample= 0.7
    )

    model.fit(X_train, train_df[TARGET])

    joblib.dump(model, "api/models/xgb_model.pkl")
    joblib.dump(scaler, "api/models/scaler.pkl")

    print("✅ Model trained & saved")

if __name__ == "__main__":
    main()
