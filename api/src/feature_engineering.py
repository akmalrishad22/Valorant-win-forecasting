def add_team_wr(df):
    df["team_wr"] = (
        df.groupby("team")["win"]
        .transform(lambda x: x.shift().rolling(10, min_periods=3).mean())
    )
    return df

def add_team_map_wr(df):
    df["team_map_wr"] = (
        df.groupby(["team", "map_name"])["win"]
        .transform(lambda x: x.shift().rolling(10, min_periods=2).mean())
    )
    return df

def add_recent_form(df):
    df["recent_form"] = (
        df.groupby("team")["win"]
        .transform(lambda x: x.shift().rolling(5, min_periods=2).mean())
    )
    return df

def add_opp_wr(df):
    df["opp_wr"] = df.groupby("match_id")["team_wr"].shift(-1)
    return df

def add_opp_map_wr(df):
    df["opp_map_wr"] = df.groupby("match_id")["team_map_wr"].shift(-1)
    return df

def add_h2h_games(df):
    df["h2h_games"] = (
        df
        .groupby(["team", "opponent"])["win"]
        .cumcount()
    )
    return df

def add_h2h_win_diff(df):
    df["h2h_win_diff"] = (
        df
        .groupby(["team", "opponent"])["win"]
        .transform(lambda x: x.shift().cumsum())
    )
    return df

def add_overall_wr_diff(df):
    df["overall_wr_diff"] = df["team_wr"] - df["opp_wr"]
    return df

def add_map_wr_diff(df):
    df["map_wr_diff"] = df["team_map_wr"] - df["opp_map_wr"]
    return df