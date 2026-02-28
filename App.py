import streamlit as st
import requests
from streamlit_autorefresh import st_autorefresh

st.set_page_config(layout="wide")

st.markdown(
    "<h1 style='text-align:center;'>NBA SCORES</h1>",
    unsafe_allow_html=True
)


st_autorefresh(interval=30000, key="refresh")


URL = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard"

try:
    response = requests.get(URL)
    data = response.json()
    games = data.get("events", [])

    if not games:
        st.warning("No NBA games today.")
    else:
        games_per_row = 2  #This can be adjusted depending on the width of the screen
        rows = [games[i:i + games_per_row] for i in range(0, len(games), games_per_row)]

        for row_games in rows:
            cols = st.columns(len(row_games))
            for i, game in enumerate(row_games):
                col = cols[i]
                competition = game["competitions"][0]
                competitors = competition["competitors"]

                home = next(team for team in competitors if team["homeAway"] == "home")
                away = next(team for team in competitors if team["homeAway"] == "away")

                home_team = home["team"]
                away_team = away["team"]

                home_name = home_team["displayName"]
                away_name = away_team["displayName"]

                home_score = int(home.get("score", "0"))
                away_score = int(away.get("score", "0"))

                home_logo = home_team["logo"]
                away_logo = away_team["logo"]

                status = competition["status"]["type"]["shortDetail"]

                #Leading team is highlighted green
                if home_score > away_score:
                    home_color = "green"
                    away_color = "white"
                    score_size = 28
                elif away_score > home_score:
                    home_color = "white"
                    away_color = "green"
                    score_size = 28
                else:
                    home_color = away_color = "white"
                    score_size = 24

                with col:

                    st.markdown(
                        "<div style='padding:10px; margin:5px; border-radius:10px; background-color:#222;'>",
                        unsafe_allow_html=True
                    )


                    logo_col1, score_col, logo_col2 = st.columns([1, 1, 1])


                    with logo_col1:
                        st.markdown(
                            f"<div style='text-align:center;'>"
                            f"<img src='{away_logo}' width='60'><br>"
                            f"<span style='color:{away_color}; font-size:16px; font-weight:bold;'>{away_name}</span>"
                            f"</div>",
                            unsafe_allow_html=True
                        )


                    with score_col:
                        st.markdown(
                            f"<div style='text-align:center;'>"
                            f"<span style='font-size:{score_size}px; font-weight:bold;'>{away_score} - {home_score}</span><br>"
                            f"<span style='font-size:14px; color:yellow;'>{status}</span>"
                            f"</div>",
                            unsafe_allow_html=True
                        )


                    with logo_col2:
                        st.markdown(
                            f"<div style='text-align:center;'>"
                            f"<img src='{home_logo}' width='60'><br>"
                            f"<span style='color:{home_color}; font-size:16px; font-weight:bold;'>{home_name}</span>"
                            f"</div>",
                            unsafe_allow_html=True
                        )

                    st.markdown("</div>", unsafe_allow_html=True)

except Exception as e:
    st.error("Unable to load NBA data")
    st.text(str(e))