import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def scale_features(train_df, test_df, scale_cols,nonscale_cols):
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(train_df[scale_cols])
    X_test_scaled  = scaler.transform(test_df[scale_cols])

    X_train = np.hstack([X_train_scaled, train_df[nonscale_cols].values])
    X_test  = np.hstack([X_test_scaled, test_df[nonscale_cols].values])

    return X_train, X_test, scaler