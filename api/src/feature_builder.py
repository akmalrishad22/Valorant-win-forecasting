import pandas as pd

def get_last_row(df, team, map_name=None):
    if map_name is not None:
        sub = df[(df["team"] == team) & (df["map_name"] == map_name)]
        if not sub.empty:
            return sub.sort_values("match_date").iloc[-1]

    sub = df[df["team"] == team]
    if not sub.empty:
        return sub.sort_values("match_date").iloc[-1]

    return None

def build_match_features(team, opponent, map_name, df):
    team_row = get_last_row(df, team, map_name)
    opp_row  = get_last_row(df, opponent, map_name)


    def safe(v, default=0.5):
        return default if v is None or pd.isna(v) else v
    
    features = {
        "team_wr": safe(team_row["team_wr"] if team_row is not None else None),
        "team_map_wr": safe(team_row["team_map_wr"] if team_row is not None else None),
        "recent_form": safe(team_row["recent_form"] if team_row is not None else None),

        "opp_wr": safe(opp_row["team_wr"] if opp_row is not None else None),
        "opp_map_wr": safe(opp_row["team_map_wr"] if opp_row is not None else None),

        "h2h_games": safe(team_row["h2h_games"] if team_row is not None else 0, 0),
        "h2h_win_diff": safe(team_row["h2h_win_diff"] if team_row is not None else 0, 0),

        "overall_wr_diff": safe(
            (team_row["team_wr"] if team_row is not None else 0.5) -
            (opp_row["team_wr"] if opp_row is not None else 0.5)
        ),

        "map_wr_diff": safe(
            (team_row["team_map_wr"] if team_row is not None else 0.5) -
            (opp_row["team_map_wr"] if opp_row is not None else 0.5)
        ),
    }

    return features