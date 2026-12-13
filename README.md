# E-commerce Customer Analysis

## Project Overview
This project analyzes sample e-commerce order data using Python. It explores sales performance, customer spending, product performance, and city-wise revenue.

An interactive dashboard was developed using Streamlit to make the analysis easy to understand.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

## Project Features
- Data loading and exploration
- Data cleaning and preprocessing
- Revenue and Average Order Value (AOV) calculation
- Customer spending analysis
- Category-wise sales analysis
- City-wise revenue analysis
- Monthly sales trend visualization
- Interactive dashboard with filters
- CSV download option

## Key Dashboard Metrics
- Total Revenue: ₹36,149
- Total Orders: 30
- Unique Customers: 30
- Average Order Value: ₹1,204.97

## Project Structure
- `ecommerce_customer_orders.csv` – Original dataset
- `analysis.py` – Data exploration
- `data_cleaning.py` – Data cleaning
- `sales_analysis.py` – Sales analysis
- `customer_analysis.py` – Customer analysis
- `visualization.py` – Data visualizations
- `dashboard.py` – Interactive Streamlit dashboard
- `cleaned_ecommerce_data.csv` – Cleaned dataset
- `sales_analysis_data.csv` – Sales analysis dataset

## How to Run the Project

1. Install the required libraries:

   `pip install pandas numpy matplotlib seaborn streamlit`

2. Open the project folder in VS Code.

3. Run the dashboard:

   `python -m streamlit run dashboard.py`

4. Open the local URL displayed in the terminal.

## Dataset
This project uses a sample dataset containing 30 e-commerce order records.

## Objective
To understand customer purchasing patterns and identify useful sales insights through data analysis and visualization.