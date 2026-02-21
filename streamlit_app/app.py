import streamlit as st
import pandas as pd

import requests

#API_URL = "http://api:8000/predict"   # docker
API_URL = "http://localhost:8000/predict"  # local dev

TEAMLIST = ['Cloud9', 'KRÜ Esports', 'LOUD', 'NRG', 'FURIA', 'G2 Esports',
       'LEVIATÁN', 'MIBR', '100 Thieves', '2Game Esports',
       'Evil Geniuses', 'Sentinels', 'Bilibili Gaming', 'Xi Lai Gaming',
       'All Gamers', 'Trace Esports', 'Dragon Ranger Gaming',
       'EDward Gaming', 'Nova Esports', 'TYLOO', 'FunPlus Phoenix',
       'JDG Esports', 'Titan Esports Club', 'Wolves Esports', 'GIANTX',
       'Team Vitality', 'Apeks', 'BBL Esports', 'Karmine Corp',
       'Team Heretics', 'FNATIC', 'FUT Esports', 'KOI', 'Natus Vincere',
       'Gentle Mates', 'Team Liquid', 'DetonatioN FocusMe',
       'Global Esports', 'T1', 'ZETA DIVISION', 'DRX', 'Paper Rex',
       'TALON', 'Team Secret', 'BOOM Esports', 'Gen.G',
       'Nongshim RedForce', 'Rex Regum Qeon']

MAPLIST = ['Lotus', 'Fracture', 'Pearl', 'Haven', 'Split', 'Ascent', 'Icebox',
       'Bind', 'Sunset', 'Corrode','Breeze']

def predict_maps(team_a, team_b, maps):
    payload = {
        "team_a": team_a,
        "team_b": team_b,
        "maps": maps
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=5)
        response.raise_for_status()
        return response.json()["results"]

    except requests.exceptions.ConnectionError:
        st.error("Prediction service is offline. Please try again later.")
        st.stop()

    except requests.exceptions.Timeout:
        st.error("Prediction service timeout. Please retry.")
        st.stop()

    except requests.exceptions.HTTPError as e:
        st.error(f"API Error: {e.response.json().get('detail','Unknown error')}")
        st.stop()

    except Exception:
        st.error("Unexpected error occurred.")
        st.stop()



st.set_page_config(
    page_title="Valorant Match Predictor",
    layout="wide"
)


st.sidebar.title("Match Setup")

team_a = st.sidebar.selectbox("Team A", TEAMLIST)
team_b = st.sidebar.selectbox("Team B", TEAMLIST)

maps = st.sidebar.multiselect(
    "Maps (order matters)",
    MAPLIST,
    max_selections=5
)

predict_btn = st.sidebar.button("Predict")


st.title("Valorant Map Series Prediction")

if not maps:
    st.info("Select at least 1 map to start prediction")
    st.stop()

required_wins = len(maps) // 2 + 1

st.caption(
    f"Series rule: first team to win **{required_wins} maps** wins the series"
)

if predict_btn:

    score_a = 0
    score_b = 0
    results = []

    api_results = predict_maps(team_a, team_b, maps)

    for item in api_results:
        map_name = item["map"]
        prob_a = item["team_a_prob"]
        prob_b = item["team_b_prob"]
        prob_b = 1 - prob_a

        if prob_a >= 0.5:
            winner = team_a
            score_a += 1
        else:
            winner = team_b
            score_b += 1

        results.append({
            "Map": map_name,
            team_a: prob_a * 100,
            team_b: prob_b * 100,
            "Winner": winner,
            "Score": f"{score_a}:{score_b}"
        })


        if score_a == required_wins or score_b == required_wins:
            break


    final_winner = team_a if score_a > score_b else team_b

    st.success(
        f"**{final_winner} wins the series {score_a}:{score_b}**"
    )


    st.subheader("Win Probability per Map")

    df_vis = pd.DataFrame(results)

    st.bar_chart(
        df_vis.set_index("Map")[[team_a, team_b]],
        horizontal=True,
        sort=False,
        width='stretch'
    )



    st.subheader("Map Details")

    st.dataframe(
        df_vis[["Map", team_a, team_b, "Winner", "Score"]],
        width='stretch'
    )
