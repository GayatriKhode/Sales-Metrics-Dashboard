# Sales Metrics Dashboard

## Project overview
An interactive sales dashboard built with Python, Streamlit, Seaborn, Matplotlib, and Pandas.
It displays four key metrics and four charts. Use the sidebar to filter by region and category.
You can also save the chart dashboard as a PNG file.

## Project structure
- `app.py` — dashboard application
- `data/sales_data.csv` — sample sales dataset
- `requirements.txt` — required Python libraries
- `sales_dashboard.png` — created after clicking the save button

## How to run
1. Install Python.
2. Open this project folder in VS Code.
3. Open the VS Code terminal.
4. Install the libraries:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

6. A browser tab will open. If it does not, copy the local URL shown in the terminal
   (usually `http://localhost:8501`) into your browser.
7. Use the sidebar filters. Click **Save dashboard as PNG** to create `sales_dashboard.png`.

## Metrics shown
- Total Sales
- Number of Records
- Units Sold
- Average Sale

## Charts shown
- Monthly Sales Trend
- Sales by Region
- Sales by Category
- Quantity Sold by Product

## Technologies
Python, Pandas, Streamlit, Seaborn, Matplotlib.

## Note
The included CSV is sample data created for learning and demonstration. Replace it with your own
dataset only if you keep the same column names: Date, Region, Category, Product, Quantity,
Unit_Price, Sales.
