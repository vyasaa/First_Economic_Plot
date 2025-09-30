import sys, pandas as pd, numpy as np, matplotlib.pyplot as plt
print("Python:", sys.version)
print("Pandas:", pd.__version__)
plt.plot([1,2,3], [1,4,9])
plt.title("Test plot")
plt.show()

from fredapi import Fred
fred = Fred(api_key="77a7e24df34006aaf0f6ce60321d1ec4")
cpi = fred.get_series('CPIAUCSL')
print("Latest CPI:", cpi.iloc[-1])
cpi.plot(title='CPI (All Urban Consumers)')

import plotly.express as px
from fredapi import Fred

# Connect to FRED
fred = Fred(api_key="77a7e24df34006aaf0f6ce60321d1ec4")

# Example: Consumer Price Index
cpi = fred.get_series('CPIAUCSL')

# Convert to DataFrame for Plotly
cpi_df = cpi.reset_index()
cpi_df.columns = ['Date', 'CPI']

# Create interactive line chart
fig = px.line(cpi_df, x='Date', y='CPI', title="Consumer Price Index (CPI)")

import plotly.express as px
import plotly.io as pio

pio.renderers.default = "browser"   # force open in default browser

fig = px.line(cpi_df, x="Date", y="CPI", title="Consumer Price Index")
fig.show()

# Plot GDP, CPI, and unemployment together with dropdowns or checkboxes so you can toggle series on/off:
from fredapi import Fred
import pandas as pd

fred = Fred(api_key="77a7e24df34006aaf0f6ce60321d1ec4")

# GDP (quarterly, billions of chained 2012 dollars)
gdp = fred.get_series('GDP')
gdp_df = gdp.reset_index()
gdp_df.columns = ['Date', 'GDP']

# CPI (monthly, all urban consumers)
cpi = fred.get_series('CPIAUCSL')
cpi_df = cpi.reset_index()
cpi_df.columns = ['Date', 'CPI']

# Unemployment rate (monthly, %)
unemp = fred.get_series('UNRATE')
unemp_df = unemp.reset_index()
unemp_df.columns = ['Date', 'Unemployment']

import plotly.graph_objects as go

fig = go.Figure()

fig.add_trace(go.Scatter(x=gdp_df['Date'], y=gdp_df['GDP'], name="GDP"))
fig.add_trace(go.Scatter(x=cpi_df['Date'], y=cpi_df['CPI'], name="CPI"))
fig.add_trace(go.Scatter(x=unemp_df['Date'], y=unemp_df['Unemployment'], name="Unemployment"))

fig.update_layout(
    title="US Economic Indicators",
    hovermode="x unified",
    xaxis_title="Date"
)

fig.show()

import plotly.graph_objects as go

fig = go.Figure()

# CPI on left Y-axis
fig.add_trace(go.Scatter(
    x=cpi_df['Date'], y=cpi_df['CPI'],
    name="CPI (Index)",
    line=dict(color="blue")
))

# Unemployment on left Y-axis
fig.add_trace(go.Scatter(
    x=unemp_df['Date'], y=unemp_df['Unemployment'],
    name="Unemployment (%)",
    line=dict(color="red")
))

# GDP on right Y-axis
fig.add_trace(go.Scatter(
    x=gdp_df['Date'], y=gdp_df['GDP'],
    name="GDP (Billions USD)",
    line=dict(color="green"),
    yaxis="y2"   # <-- tells Plotly to use the secondary axis
))

# Layout with dual axes
fig.update_layout(
    title="US Economic Indicators",
    xaxis=dict(title="Date"),
    yaxis=dict(
        title="CPI / Unemployment",
        side="left"
    ),
    yaxis2=dict(
        title="GDP",
        overlaying="y",   # overlay on same x-axis
        side="right"      # place on right side
    ),
    hovermode="x unified"
)

fig.show()

#Plot corelation coefficient between US GDP and CPI

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from fredapi import Fred
from scipy.stats import pearsonr

fred = Fred(api_key="77a7e24df34006aaf0f6ce60321d1ec4")

# Fetch data
gdp = fred.get_series('GDP')          # Quarterly GDP
cpi = fred.get_series('CPIAUCSL')     # Monthly CPI

# Convert to DataFrames
gdp_df = gdp.reset_index()
gdp_df.columns = ['Date', 'GDP']

cpi_df = cpi.reset_index()
cpi_df.columns = ['Date', 'CPI']

# Resample CPI to quarterly (average)
cpi_q = cpi_df.set_index('Date').resample('Q').mean().reset_index()

# Merge on Date
merged = pd.merge(gdp_df, cpi_q, on='Date', how='inner')

corr, _ = pearsonr(merged['GDP'], merged['CPI'])
print("Correlation coefficient:", corr)

print(merged.head())
print("Number of rows:", len(merged))

# Set index to Date
gdp_q = gdp_df.set_index('Date')
cpi_m = cpi_df.set_index('Date')

# Resample CPI to quarterly, matching GDP's quarter end
cpi_q = cpi_m.resample('Q').mean()

# Join on the same quarterly index
merged = gdp_q.join(cpi_q, how='inner').reset_index()

print(merged.head())
print("Number of rows:", len(merged))


plt.figure(figsize=(8,6))
sns.regplot(x='GDP', y='CPI', data=merged, scatter_kws={'alpha':0.6})

plt.title("Correlation between US GDP and CPI")
plt.xlabel("GDP (Billions, Quarterly)")
plt.ylabel("CPI (Index, Quarterly Avg)")

# Annotate correlation coefficient
plt.text(
    0.05, 0.95,
    f"Correlation: {corr:.2f}",
    transform=plt.gca().transAxes,
    fontsize=12,
    verticalalignment='top',
    bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", alpha=0.5)
)

plt.show()

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from fredapi import Fred
from scipy.stats import pearsonr

fred = Fred(api_key="77a7e24df34006aaf0f6ce60321d1ec4")

# Fetch GDP (quarterly) and CPI (monthly)
gdp = fred.get_series('GDP').reset_index()
gdp.columns = ['Date', 'GDP']

cpi = fred.get_series('CPIAUCSL').reset_index()
cpi.columns = ['Date', 'CPI']

# Merge CPI to the nearest GDP quarter date
merged = pd.merge_asof(
    gdp.sort_values('Date'),
    cpi.sort_values('Date'),
    on='Date',
    direction='backward'
)

print("Number of rows:", len(merged))
print(merged.head())

corr, _ = pearsonr(merged['GDP'], merged['CPI'])

plt.figure(figsize=(8,6))
sns.regplot(x='GDP', y='CPI', data=merged, scatter_kws={'alpha':0.6})

plt.title("Correlation between US GDP and CPI")
plt.xlabel("GDP (Billions, Quarterly)")
plt.ylabel("CPI (Index)")

plt.text(
    0.05, 0.95,
    f"Correlation: {corr:.2f}",
    transform=plt.gca().transAxes,
    fontsize=12,
    verticalalignment='top',
    bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", alpha=0.5)
)

plt.show()

import pandas as pd
import plotly.express as px
from fredapi import Fred
from scipy.stats import pearsonr

fred = Fred(api_key="77a7e24df34006aaf0f6ce60321d1ec4")

# Fetch GDP (quarterly) and CPI (monthly)
gdp = fred.get_series('GDP').reset_index()
gdp.columns = ['Date', 'GDP']

cpi = fred.get_series('CPIAUCSL').reset_index()
cpi.columns = ['Date', 'CPI']

# Align CPI to GDP quarters (nearest earlier CPI value for each GDP date)
merged = pd.merge_asof(
    gdp.sort_values('Date'),
    cpi.sort_values('Date'),
    on='Date',
    direction='backward'
)

# Compute correlation
corr, _ = pearsonr(merged['GDP'], merged['CPI'])

# Interactive scatter with regression line
fig = px.scatter(
    merged, x="GDP", y="CPI",
    trendline="ols",  # adds regression line
    title="Correlation between US GDP and CPI"
)

# Add annotation for correlation coefficient
fig.add_annotation(
    x=0.05, y=0.95,
    xref="paper", yref="paper",
    text=f"Correlation: {corr:.2f}",
    showarrow=False,
    font=dict(size=12, color="black"),
    bgcolor="lightyellow",
    bordercolor="black"
)

# Force open in browser
import plotly.io as pio
pio.renderers.default = "browser"

fig.show()

merged = pd.merge_asof(
    gdp.sort_values('Date'),
    cpi.sort_values('Date'),
    on='Date',
    direction='backward'
)

# Drop rows with NaN values
merged = merged.dropna(subset=['GDP', 'CPI'])

print("Number of rows after cleaning:", len(merged))
print(merged.head())

from scipy.stats import pearsonr

if len(merged) > 1:
    corr, _ = pearsonr(merged['GDP'], merged['CPI'])
    print("Correlation coefficient:", corr)
else:
    print("Not enough data points to compute correlation.")

import plotly.express as px
import plotly.io as pio

fig = px.scatter(
    merged, x="GDP", y="CPI",
    trendline="ols",
    title="Correlation between US GDP and CPI"
)

# Add correlation annotation
fig.add_annotation(
    x=0.05, y=0.95,
    xref="paper", yref="paper",
    text=f"Correlation: {corr:.2f}",
    showarrow=False,
    font=dict(size=12, color="black"),
    bgcolor="lightyellow",
    bordercolor="black"
)

pio.renderers.default = "browser"
fig.show()
