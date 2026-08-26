# USD Currency Comparator

A Streamlit app for comparing major currencies against USD over multiple years and forecasting future exchange rates with machine learning.

INR is included by default and is automatically added if removed from the selection.

## Features

- Historical exchange-rate download from the Frankfurter API
- Major currency comparison against USD
- Normalized trend view for fair visual comparison
- Yearly average, minimum, and maximum summaries
- Forecasting with:
  - Random Forest Regressor
  - Linear Regression
  - Prophet, optional
- Local CSV caching in `data/cache`
- CSV export from the app

## Project Structure

```text
.
|-- app.py
|-- requirements.txt
|-- README.md
`-- data/
    `-- cache/
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

For the optional Prophet model:

```bash
pip install prophet
```

## Run

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal.

## Data Source

The app uses the public Frankfurter API:

```text
https://api.frankfurter.app
```

The rates are loaded with `from=USD`, so a value like `83.2` for INR means `1 USD = 83.2 INR`.

## Notes

Exchange-rate forecasts are educational estimates, not financial advice. For better production accuracy, add more macroeconomic indicators, model backtesting, and external validation.
