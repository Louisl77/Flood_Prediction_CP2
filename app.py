from pathlib import Path
import json

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


st.set_page_config(
    page_title="Sibu Historical Prediction Explorer",
    layout="wide"
)

folder = Path(__file__).resolve().parent

# Check that the required files are present
required_files = [
    "Test_Predictions.csv",
    "Pilot_Summary.json"
]

missing_files = [
    name for name in required_files
    if not (folder / name).exists()
]

if missing_files:
    st.error(
        "Put these files beside app.py: "
        + ", ".join(missing_files)
    )
    st.stop()

# Load your actual results
summary = json.loads(
    (folder / "Pilot_Summary.json").read_text(
        encoding="utf-8"
    )
)

data = pd.read_csv(
    folder / "Test_Predictions.csv",
    parse_dates=["target_date", "latest_weather_date"]
).sort_values("target_date")

model_name = summary["selected_model_by_validation_AP"]
threshold = float(summary["thresholds"][model_name])
score_column = model_name + "_score"

# Page introduction
st.title("Sibu Historical Prediction Explorer")

st.caption(
    "Research prototype displaying saved model outputs "
    "from the historical test period."
)

st.write("Selected model:", model_name)

# Select a date from the actual results
date_options = data["target_date"].dt.date.tolist()

selected_date = st.selectbox(
    "Select a target date",
    date_options
)

record = data.loc[
    data["target_date"].dt.date == selected_date
].iloc[0]

score = float(record[score_column])
alert = score >= threshold

# Display the selected result
col1, col2, col3, col4 = st.columns(4)

col1.metric("Model score", f"{score:.3f}")
col2.metric("Threshold", f"{threshold:.2f}")

col3.metric(
    "Model decision",
    "Alert triggered" if alert else "No alert triggered"
)

col4.metric(
    "Archive record",
    "Record found"
    if record["reported_event"] == 1
    else "No matching record"
)

st.write(
    "Latest weather date used:",
    record["latest_weather_date"].date()
)

# Plot the historical scores
st.subheader("Test-period score history")

fig, ax = plt.subplots(figsize=(12, 3.5))

ax.plot(
    data["target_date"],
    data[score_column],
    color="#24465B",
    linewidth=1,
    label="Model score"
)

ax.axhline(
    threshold,
    color="#B76B32",
    linestyle="--",
    label="Fixed threshold"
)

recorded_dates = data.loc[
    data["reported_event"] == 1,
    "target_date"
]

ax.scatter(
    recorded_dates,
    [-0.04] * len(recorded_dates),
    marker="|",
    color="black",
    label="Matching recorded date"
)

ax.set_ylabel("Model score")
ax.set_ylim(-0.08, 1.05)
ax.legend()

fig.autofmt_xdate()
fig.tight_layout()

st.pyplot(fig)
plt.close(fig)

# Explain the meaning of the outputs
st.info(
    "The model score is uncalibrated and is not a verified "
    "flood probability. No matching record does not confirm "
    "a flood-free day. This prototype displays historical "
    "results and does not provide live flood warnings."
)