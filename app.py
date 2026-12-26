# Road crash injuries across Nigeria's six geopolitical zones
# Author: Habibat Abdulkareem (built with help from Claude Code)
# To run it:  streamlit run app.py

from pathlib import Path

import pandas as pd        # pandas works with tables of data
import plotly.express as px  # Plotly draws the charts
import streamlit as st     # Streamlit turns this script into a web page

# ---------- SETTINGS ----------

# The CSV sits in the same folder as this file.
DATA_FILE = Path(__file__).parent / "Nigerian_Road_Traffic_Crashes_2020_2024.csv"

# The title at the top of the page.
TITLE = "Injuries per Crash: How Nigeria's Six Zones Compare"

# The findings, shown as bullet points near the end of the page.
FINDINGS = [
    (
        "**Zones:** North West (3.95) and North East (3.76) had the most injuries per "
        "crash, and South West (2.36) had the fewest. North Central had the most crashes "
        "(14,478) but came fourth, so more crashes did not mean more injuries per crash."
    ),
    (
        "**Time:** Injuries per crash rose from 2.76 in Q3 2023 to 3.36 in Q4 2023, the "
        "highest of the 14 quarters. Every zone went up except South West. The figure was "
        "still 3.25 in Q1 2024, but two quarters are too few to call this a long-term "
        "trend."
    ),
    (
        "**States:** One zone can hide big differences between its states. Yobe had the "
        "highest figure in the country (5.37) and Lagos had the lowest (1.56). FCT had "
        "the most crashes (4,852) but the second-lowest figure (1.81)."
    ),
]

# One colour for every bar: the bar's LENGTH shows the value, not its colour.
BAR_COLOUR = "#257de0"

# The CSV has no zone column, so we list the states in each zone here.
ZONES = {
    "North Central": ["Benue", "FCT", "Kogi", "Kwara", "Nasarawa", "Niger", "Plateau"],
    "North East": ["Adamawa", "Bauchi", "Borno", "Gombe", "Taraba", "Yobe"],
    "North West": ["Jigawa", "Kaduna", "Kano", "Katsina", "Kebbi", "Sokoto", "Zamfara"],
    "South East": ["Abia", "Anambra", "Ebonyi", "Enugu", "Imo"],
    "South South": ["Akwa Ibom", "Bayelsa", "Cross River", "Delta", "Edo", "Rivers"],
    "South West": ["Ekiti", "Lagos", "Ogun", "Ondo", "Osun", "Oyo"],
}


# ---------- LOAD THE DATA ----------

@st.cache_data  # remember the result, so the file is not re-read on every click
def load_data():
    """Read the CSV and add a Zone column. The CSV file itself is never changed."""
    data = pd.read_csv(DATA_FILE)

    # Turn the list above around, so we can look up a state and get its zone.
    state_to_zone = {}
    for zone, states in ZONES.items():
        for state in states:
            state_to_zone[state] = zone

    data["Zone"] = data["State"].map(state_to_zone)
    return data


def quarters_in_time_order(data):
    """Sort by year first, then quarter: "Q4 2020" comes before "Q1 2021"."""
    return sorted(data["Quarter"].unique(), key=lambda q: (q[-4:], q[:2]))


def injuries_per_crash_by(data, column):
    """Add up crashes and injuries for each group, THEN divide."""
    totals = data.groupby(column, as_index=False)[["Total_Crashes", "Num_Injured"]].sum()
    totals["Injuries_Per_Crash"] = totals["Num_Injured"] / totals["Total_Crashes"]
    return totals


def show_bar_chart(table, name_column):
    """Draw one sideways bar per row, with the highest at the top."""
    table = table.sort_values("Injuries_Per_Crash")  # Plotly draws the last row at the top

    chart = px.bar(
        table,
        x="Injuries_Per_Crash",
        y=name_column,
        orientation="h",  # sideways bars leave room for names on a phone
        text="Injuries_Per_Crash",
        custom_data=["Total_Crashes", "Num_Injured"],
        color_discrete_sequence=[BAR_COLOUR],
    )
    chart.update_traces(
        texttemplate="%{x:.2f}",  # show two decimal places beside each bar
        textposition="outside",
        cliponaxis=False,
        hovertemplate=(
            "<b>%{y}</b><br>Injuries per crash: %{x:.2f}"
            "<br>Crashes: %{customdata[0]:,}<br>Injured: %{customdata[1]:,}<extra></extra>"
        ),
    )
    # Start at zero so bar lengths are fair, and leave space for the labels.
    longest_bar = table["Injuries_Per_Crash"].max()
    chart.update_xaxes(
        range=[0, longest_bar * 1.15], title="Injured people per crash", fixedrange=True
    )
    chart.update_yaxes(title=None, fixedrange=True)  # fixedrange: no accidental zooming
    chart.update_layout(
        height=90 + 45 * len(table), bargap=0.35, margin=dict(l=0, r=10, t=10, b=0)
    )
    st.plotly_chart(chart, config={"displayModeBar": False})


def show_table(table):
    """Show the numbers behind a chart, with readable column names."""
    st.dataframe(
        table,
        hide_index=True,
        column_config={
            "Total_Crashes": st.column_config.NumberColumn("Crashes", format="localized"),
            "Num_Injured": st.column_config.NumberColumn("Injured", format="localized"),
            "Injuries_Per_Crash": st.column_config.NumberColumn(
                "Injuries per crash", format="%.2f"
            ),
        },
    )


def show_footer():
    """Show the author, the data source and the licence."""
    st.divider()
    st.caption(
        "Made by **Habibat Abdulkareem** for the DeepTech_Ready / 3MTT "
        "\"Festivity With Data\" challenge, with help from Claude Code.\n\n"
        "Data: [Nigerian Traffic Crashes (2020-2024)]"
        "(https://www.kaggle.com/datasets/akinniyiakinwande/nigerian-traffic-crashes-2020-2024) "
        "by Akinniyi Akinwande on Kaggle, licensed under "
        "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). "
        "Changes: states were grouped into zones, and totals and rates were calculated. "
        "The original file was not edited."
    )


# ---------- PAGE TOP ----------

st.set_page_config(page_title="Injuries per crash by zone", layout="centered")

crashes = load_data()
all_quarters = quarters_in_time_order(crashes)

st.title(TITLE)
st.write(
    "How do injuries per crash differ across Nigeria's six geopolitical zones? "
    "This page uses recorded crashes from Q4 2020 to Q1 2024."
)

# ---------- FILTERS ----------

chosen_zones = st.multiselect("Zones", list(ZONES), default=list(ZONES))

first_quarter, last_quarter = st.select_slider(
    "Quarters (from, to)",
    options=all_quarters,
    value=(all_quarters[0], all_quarters[-1]),
)

# If no zone is chosen, show a friendly message and the footer, then stop here.
if not chosen_zones:
    st.info("Nothing to show yet. Please choose at least one zone above.")
    show_footer()
    st.stop()

# Keep only the rows that match the filters.
start = all_quarters.index(first_quarter)
end = all_quarters.index(last_quarter)
chosen_quarters = all_quarters[start : end + 1]

filtered = crashes[
    crashes["Zone"].isin(chosen_zones) & crashes["Quarter"].isin(chosen_quarters)
]

# ---------- KEY NUMBERS ----------

# Add up the totals FIRST, then divide.
total_crashes = filtered["Total_Crashes"].sum()
total_injured = filtered["Num_Injured"].sum()
injuries_per_crash = total_injured / total_crashes

col1, col2, col3 = st.columns(3)
col1.metric("Crashes", f"{total_crashes:,}")
col2.metric("People injured", f"{total_injured:,}")
col3.metric("Injuries per crash", f"{injuries_per_crash:.2f}")

# ---------- MAIN CHART: ZONES ----------

st.subheader("Injuries per crash by zone")

by_zone = injuries_per_crash_by(filtered, "Zone")
show_bar_chart(by_zone, "Zone")

st.caption(
    "Each bar is total injured divided by total crashes, for the quarters chosen above."
)

# The same numbers as a table, for anyone who prefers to read them.
with st.expander("See these numbers as a table"):
    show_table(by_zone.sort_values("Injuries_Per_Crash", ascending=False))

# ---------- TREND CHART: QUARTERS ----------

st.subheader("Injuries per crash over time")

by_quarter = injuries_per_crash_by(filtered, "Quarter")

# groupby sorts quarters alphabetically, so put them back in time order.
by_quarter = by_quarter.set_index("Quarter").loc[chosen_quarters].reset_index()

# Label only the highest and lowest points, so the chart stays easy to read.
highest = by_quarter["Injuries_Per_Crash"].max()
lowest = by_quarter["Injuries_Per_Crash"].min()
by_quarter["Label"] = [
    f"{value:.2f}" if value in (highest, lowest) else ""
    for value in by_quarter["Injuries_Per_Crash"]
]

trend_chart = px.line(
    by_quarter,
    x="Quarter",
    y="Injuries_Per_Crash",
    text="Label",
    markers=True,  # a dot for each quarter
    custom_data=["Total_Crashes", "Num_Injured"],
    color_discrete_sequence=[BAR_COLOUR],
)
trend_chart.update_traces(
    line_width=2,
    marker_size=8,
    textposition="top center",
    cliponaxis=False,
    hovertemplate=(
        "<b>%{x}</b><br>Injuries per crash: %{y:.2f}"
        "<br>Crashes: %{customdata[0]:,}<br>Injured: %{customdata[1]:,}<extra></extra>"
    ),
)
trend_chart.update_xaxes(
    type="category",  # treat quarters as names and keep the order we gave
    categoryorder="array",
    categoryarray=chosen_quarters,
    tickmode="linear",  # show every quarter
    tickangle=-90,
    title=None,
    fixedrange=True,
)
trend_chart.update_yaxes(
    range=[0, highest * 1.2], title="Injured people per crash", fixedrange=True
)
trend_chart.update_layout(height=340, margin=dict(l=0, r=10, t=10, b=0))
st.plotly_chart(trend_chart, config={"displayModeBar": False})

st.caption(
    "The line combines all the zones chosen above. To see one zone's trend, "
    "choose only that zone in the filter."
)

with st.expander("See the quarterly numbers as a table"):
    show_table(by_quarter.drop(columns="Label"))

# ---------- STATE CHART: INSIDE ONE ZONE ----------

st.subheader("States inside one zone")

# Only offer the zones chosen in the filter at the top.
one_zone = st.selectbox(
    "Choose a zone to look inside", [zone for zone in ZONES if zone in chosen_zones]
)

by_state = injuries_per_crash_by(filtered[filtered["Zone"] == one_zone], "State")
show_bar_chart(by_state, "State")

# The zone's own figure, so each state can be compared with it.
zone_rate = by_state["Num_Injured"].sum() / by_state["Total_Crashes"].sum()
st.caption(
    f"{one_zone} as a whole: {zone_rate:.2f} injuries per crash. Be careful with states "
    "that have few crashes, because one big crash can change their figure a lot."
)

with st.expander("See the state numbers as a table"):
    show_table(by_state.sort_values("Injuries_Per_Crash", ascending=False))

# ---------- FINDINGS ----------

st.subheader("What I found")
st.caption("These findings use all zones and all quarters, so the filters do not change them.")
for finding in FINDINGS:
    st.markdown(f"- {finding}")

# ---------- DATA QUALITY NOTES ----------

st.subheader("Data quality notes")
st.markdown(
    """
I checked the file before using it: 518 rows, 37 states (including FCT), 14 quarters,
and no missing values or duplicates.

Some columns have problems. I did not correct them, and **no chart on this page uses them**:

- **Speed (SPV) and fatigue (FTQ), Q3 2021 to Q3 2022:** these two columns may have been
  swapped. Speed cases fall from 2,162 to 10 in one quarter, while fatigue cases jump from
  36 to 2,153. This is suspected, not proven.
- **Vehicles involved, Q3 2022:** the file shows only 221 vehicles for 3,412 crashes,
  which cannot be right.
- **Other factors, Q3 2022:** 36 of the 37 values are negative, but a count cannot be
  below zero.
"""
)

# ---------- LIMITATIONS ----------

st.subheader("Limitations")
st.markdown(
    """
- **Only recorded crashes are counted.** If small crashes are not reported in some places,
  injuries per crash will look higher there.
- **This is not a measure of how dangerous a zone is.** The data has no population, traffic
  or road length, so it cannot show how likely a crash is.
- **The data cannot explain why zones differ.** One possible reason is more people in each
  vehicle, but passenger numbers are not in the file.
- **Small numbers can jump.** In a state with few crashes, one big crash can change the
  figure a lot.
- **I added the zones myself.** The file only has states, so I used Nigeria's standard
  six-zone grouping, with FCT in North Central.
"""
)

show_footer()
