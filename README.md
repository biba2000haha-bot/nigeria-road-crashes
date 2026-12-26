# Injuries per Crash: How Nigeria's Six Zones Compare

A one-page dashboard by **Habibat Abdulkareem** for the DeepTech_Ready / 3MTT
"Festivity With Data" challenge (Data Analysis and Visualization).

**Live app:** https://nigeria-road-crashes-5x3g7xxxftzab7ohpn7dfy.streamlit.app/

## The question

How do injuries per crash differ across Nigeria's six geopolitical zones, from Q4 2020 to
Q1 2024?

## What I found

- **Zones:** North West (3.95) and North East (3.76) had the most injuries per crash, and
  South West (2.36) had the fewest. North Central had the most crashes (14,478) but came
  fourth, so more crashes did not mean more injuries per crash.
- **Time:** Injuries per crash rose from 2.76 in Q3 2023 to 3.36 in Q4 2023, the highest
  of the 14 quarters. Every zone went up except South West. The figure was still 3.25 in
  Q1 2024, but two quarters are too few to call this a long-term trend.
- **States:** One zone can hide big differences between its states. Yobe had the highest
  figure in the country (5.37) and Lagos had the lowest (1.56). FCT had the most crashes
  (4,852) but the second-lowest figure (1.81).

## What the app shows

- Filters for zone and quarter
- Total crashes, people injured, and injuries per crash
- Injuries per crash by zone, by quarter, and by state inside one zone
- Data quality notes and limitations

## How the numbers are calculated

Injuries per crash = total people injured ÷ total crashes.

Totals are added up first and divided afterwards. Averaging the states' own rates would give
a state with very few crashes as much weight as a state with thousands.

The data has no zone column, so `app.py` groups the states like this:

| Zone | States |
|---|---|
| North Central | Benue, FCT, Kogi, Kwara, Nasarawa, Niger, Plateau |
| North East | Adamawa, Bauchi, Borno, Gombe, Taraba, Yobe |
| North West | Jigawa, Kaduna, Kano, Katsina, Kebbi, Sokoto, Zamfara |
| South East | Abia, Anambra, Ebonyi, Enugu, Imo |
| South South | Akwa Ibom, Bayelsa, Cross River, Delta, Edo, Rivers |
| South West | Ekiti, Lagos, Ogun, Ondo, Osun, Oyo |

## Data

[Nigerian Traffic Crashes (2020-2024)](https://www.kaggle.com/datasets/akinniyiakinwande/nigerian-traffic-crashes-2020-2024)
by Akinniyi Akinwande on Kaggle, licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Each row is one state in one quarter: 518 rows, 37 states (including FCT) and 14 quarters.
The CSV in this repository is the original file, unedited. The zones, totals and rates are
worked out in the app.

### Known problems in the data

These were not corrected, and no chart uses these columns.

- **Speed (`SPV`) and fatigue (`FTQ`)** may have been swapped from Q3 2021 to Q3 2022. This is
  suspected, not proven.
- **`Total_Vehicles_Involved`** is wrong in Q3 2022: 221 vehicles for 3,412 crashes.
- **`Other_Factors`** has 36 negative values in Q3 2022.

## Limitations

- Only recorded crashes are counted. Where small crashes go unreported, injuries per crash
  will look higher.
- Injuries per crash does not show how likely a crash is, or how dangerous a zone is.
- The data cannot explain why zones differ.
- In states with few crashes, one big crash can change the figure a lot.

## Run it on your computer

You need Python 3.11 or newer (tested with Python 3.14). In a terminal, inside this folder:

```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Credits

- **Data:** Akinniyi Akinwande (see above).
- **Claude Code**, an AI coding assistant by Anthropic, helped with this project. It wrote and
  tested the code, and drafted the title, findings, data notes and this README. I chose the
  question and approved the plan.
- **Isah Abdulmalik** built an earlier dashboard on road crash deaths by state. This project
  asks a different question, about injuries and zones.
- **Tools:** [Streamlit](https://streamlit.io), [Plotly](https://plotly.com/python/) and
  [pandas](https://pandas.pydata.org).
