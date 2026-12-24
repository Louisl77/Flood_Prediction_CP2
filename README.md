# Flood_Prediction_CP2
Capstone Project 2: Machine learning analysis of next-day reported flood-event dates in Sibu, Sarawak, with a Streamlit prototype for exploring historical predictions.

## Running the prototype

Keep app.py, Test_Predictions.csv and Pilot_Summary.json
in the same folder.

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python -m streamlit run app.py
```

This prototype displays saved historical predictions.
It does not provide live flood warnings.

## Supporting Kaggle experiment

The kaggle_benchmark folder contains the earlier Kaggle experiment
discussed in the report. Its target uses categories derived from the
dataset's FloodProbability score. These categories are different from
the reported-event labels used in the main Sarawak study.

### Kaggle dataset

Dataset: [Regression with a Flood Prediction Dataset](https://www.kaggle.com/competitions/playground-series-s4e5/data?select=train.csv)

Download train.csv from the link above and upload it when prompted
by the Kaggle analysis notebook. A Kaggle account may be required.
