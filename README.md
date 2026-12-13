# Sales Metrics Dashboard

An interactive sales dashboard built with Python, Streamlit, Pandas, Seaborn, and Matplotlib.

## Files
- `app.py` — dashboard application
- `sales_data.csv` — sample dataset (kept beside `app.py`)
- `requirements.txt` — Python dependencies
- `sales_dashboard.png` — generated when you click the save button

## Run in VS Code
Open this folder in VS Code and run these commands in the terminal:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL shown in the terminal (usually http://localhost:8501).

## Dashboard metrics
- Total Sales
- Number of Records
- Units Sold
- Average Sale

## Charts
- Monthly Sales Trend
- Sales by Region
- Sales by Category
- Quantity Sold by Product

Use the sidebar to filter by region and category. Click **Save dashboard as PNG** to save
`sales_dashboard.png` in the project folder and use the download button to download it.

The included CSV contains sample learning data, not real business records.
