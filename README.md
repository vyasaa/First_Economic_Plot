# US GDP–CPI Correlation Analysis 📈

This project fetches **US GDP (Gross Domestic Product)** and **CPI (Consumer Price Index)** data from the [Federal Reserve Economic Data (FRED)](https://fred.stlouisfed.org/) API, aligns them on a quarterly basis, and produces an **interactive Plotly scatter plot** showing their correlation. The script also computes and displays the Pearson correlation coefficient directly on the chart.

---

## ✨ Features
- Pulls GDP (quarterly) and CPI (monthly) data from FRED
- Aligns CPI to GDP quarters for accurate comparison
- Computes Pearson correlation coefficient
- Generates an **interactive Plotly scatter plot** with:
  - Hover tooltips
  - Zoom and pan
  - Regression line (trendline)
  - Annotated correlation coefficient

---

## 📂 Project Structure


---

## ⚙️ Requirements
- Python 3.8+
- Packages:
  - `fredapi`
  - `pandas`
  - `plotly`
  - `scipy`

Install dependencies:
```bash
pip install fredapi pandas plotly scipy
