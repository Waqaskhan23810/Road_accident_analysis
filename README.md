# Malakand Road Accident Intelligence & Safety Analysis

A Python, Streamlit, and Jupyter project for exploring synthetic road-accident records from Malakand Division (2023-2025).

> [!IMPORTANT]
> **All data is synthetic.** The repository contains 5,000 practice records generated with seed 42. It is not official accident data and must not be used for real-world policy or safety decisions. This project contains descriptive analysis only; no machine-learning model is used.

## Features

- Interactive Streamlit dashboard with district, vehicle, time, year, month, day, and weekday/weekend filters
- Accident and injury KPIs
- District, vehicle, time, yearly, monthly, weekday, and district-vehicle visualizations
- Filtered data table and CSV download
- Jupyter notebook containing assessment, cleaning, EDA, and explanations
- Reproducible PDF report

## Project structure

```text
app.py                              # Recommended Streamlit entry point
src/dashboard.py                    # Alternative dashboard entry point
src/config.py                       # Data paths, categories, and project notice
src/data_generation.py              # Generate the reproducible synthetic dataset
src/data_assessment.py              # Dataset quality assessment
src/data_cleaning.py                # Cleaning and derived-feature logic
src/make_pdf.py                     # Build the complete PDF report
notebooks/                          # Complete analysis notebook
data/raw/                           # Synthetic raw data
data/processed/                     # Cleaned data
Malakand_Complete_Report.pdf        # Generated report
```

## Windows setup (Python 3.11+)

Open **VS Code** or **Anaconda Prompt** inside this repository, then run:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If `python` is not available, try `py -3`.

## Run the Streamlit dashboard

```bat
streamlit run app.py
```

Open the local URL printed by Streamlit (normally `http://localhost:8501`). Use the sidebar to filter data. Use **Clear all filters** to reset the dashboard.

## Run the notebook

```bat
python -m notebook
```

Open [notebooks/Complete_Road_Accident_Analysis.ipynb](notebooks/Complete_Road_Accident_Analysis.ipynb), select the project `.venv` kernel, then choose **Kernel > Restart and Run All**.

## Reproduce or rebuild data

The repository already contains the processed data. To regenerate both raw and cleaned data:

```bat
python src/data_generation.py
python src/data_cleaning.py
```

To rebuild the PDF report:

```bat
python src/make_pdf.py
```

To include dashboard screenshots:

```bat
python src/make_pdf.py path\to\dashboard-1.png path\to\dashboard-2.png
```

## Run tests

```bat
python -m pytest
```

## Technology stack

- Python and pandas
- Streamlit
- Plotly
- Jupyter
- NumPy
- ReportLab
- pytest

## Data dictionary

| Column | Meaning |
|---|---|
| `record_id` | Unique synthetic record identifier |
| `date` | Accident date from 2023-01-01 to 2025-12-31 |
| `district` | One of 11 Malakand Division districts |
| `vehicle_type` | Motorcycle, car, rickshaw, pickup, van, bus, truck, or unknown |
| `injuries` | Injured-person count |
| `time_of_day` | Morning, afternoon, evening, night, or unknown |
| `year`, `month`, `month_name` | Calendar features derived from `date` |
| `quarter`, `day`, `day_name`, `day_type` | Additional derived calendar features |
