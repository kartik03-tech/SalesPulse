# SalesPulse – Sales & Business Intelligence Dashboard
Advanced multipage Streamlit dashboard using Python, Pandas and Plotly.

## Features
- Executive KPIs, monthly revenue and profit trends
- Product/category analysis
- Customer repeat-purchase insights
- Regional and state-level analysis
- Shared filters and downloadable filtered CSV
- Dark professional theme

## Dataset
`data/sales_data.csv` contains 6,000 synthetic retail transactions from 2022–2025. It is created for portfolio demonstration, not actual company reporting.

## Run on Windows
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Project structure
- `streamlit_app.py` – executive dashboard
- `pages/` – product, customer, regional and data explorer pages
- `utils/common.py` – shared data loading, filters and theme
- `data/sales_data.csv` – generated sample dataset

## Next enhancements
Add SQL analysis, year-over-year growth, automated data-quality tests and forecasting.
