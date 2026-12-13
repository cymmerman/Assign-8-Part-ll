from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st


@st.cache_data
def load_data():
    data = pd.read_csv(Path(__file__).parent / "players.csv")
    data["YardsPerGame"] = (data["PassYards"] / data["Games"]).round(1)
    data["TDtoINT"] = (data["TD"] / data["INT"].replace(0, 1)).round(2)
    return data


st.set_page_config(page_title="QB Performance Dashboard", layout="wide")
st.title("Quarterback Performance Dashboard")
st.caption("Fictional season stats for comparing passing production and ball security")

df = load_data()

st.sidebar.header("Filters")
teams = st.sidebar.multiselect("Teams", sorted(df["Team"]), default=sorted(df["Team"]))
min_games = st.sidebar.slider(
    "Minimum games played", int(df["Games"].min()), int(df["Games"].max()), int(df["Games"].min())
)

filtered = df[df["Team"].isin(teams) & (df["Games"] >= min_games)]

if filtered.empty:
    st.warning("No players match these filters.")
    st.stop()

total_yards = filtered["PassYards"].sum()
total_td = filtered["TD"].sum()
total_int = filtered["INT"].sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Passing Yards", f"{total_yards:,}")
col2.metric("Total Touchdowns", int(total_td))
col3.metric("Yards per Game", f"{total_yards / filtered['Games'].sum():.1f}")
col4.metric("TD to INT Ratio", f"{total_td / max(total_int, 1):.2f}")

left, right = st.columns(2)

with left:
    st.subheader("Passing Yards per Game")
    bar = alt.Chart(filtered).mark_bar().encode(
        x=alt.X("Player:N", sort="-y", title="Player"),
        y=alt.Y("YardsPerGame:Q", title="Yards per game"),
        tooltip=["Player", "Team", "YardsPerGame"],
    ).properties(height=380)
    st.altair_chart(bar)

with right:
    st.subheader("Touchdowns vs. Interceptions")
    base = alt.Chart(filtered).encode(
        x=alt.X("INT:Q", title="Interceptions", scale=alt.Scale(zero=False, padding=30)),
        y=alt.Y("TD:Q", title="Touchdowns", scale=alt.Scale(zero=False, padding=30)),
        tooltip=["Player", "Team", "TD", "INT"],
    )
    points = base.mark_circle(size=140)
    labels = base.mark_text(dy=-12, color="gray").encode(text="Team:N")
    st.altair_chart((points + labels).properties(height=380))

st.subheader("Player Data")
st.dataframe(filtered, hide_index=True)
