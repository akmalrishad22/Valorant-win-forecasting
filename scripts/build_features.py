import pandas as pd
from api.src.feature_engineering import *

data_path = 'api/data/'

files = [
    'VCT_2025_AMERICAS_Stage_1.csv',
    'VCT_2025_AMERICAS_Stage_2.csv',
    'VCT_2025_CHINA_Stage_1.csv',
    'VCT_2025_CHINA_Stage_2.csv',
    'VCT_2025_EMEA_Stage_1.csv',
    'VCT_2025_EMEA_Stage_2.csv',
    'VCT_2025_Pacific_Stage_1.csv',
    'VCT_2025_Pacific_Stage_2.csv'
]

DATA_OUT = "api/data/processed/matches_fe.csv"

def main():
    df = pd.concat(
        [pd.read_csv(data_path + f) for f in files],
        ignore_index=True
    )
    df = df.sort_values(["match_date","team","map_order"]).reset_index(drop=True)

    df = add_team_wr(df)
    df = add_team_map_wr(df)
    df = add_recent_form(df)
    df = add_opp_wr(df)
    df = add_opp_map_wr(df)
    df = add_h2h_games(df)
    df = add_h2h_win_diff(df)
    df = add_overall_wr_diff(df)
    df = add_map_wr_diff(df)

    df.to_csv(DATA_OUT, index=False)
    print("✅ Feature engineering complete")

if __name__ == "__main__":
    main()
