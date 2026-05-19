# Uber Travel Time Dashboard 🚗

A professional, interactive Streamlit dashboard for analyzing Uber travel time data. 
This project processes a dataset of travel times between Majestic and AIM (Jan 2016 - Mar 2018) and visualizes 10 critical insights regarding congestion, traffic patterns, and temporal trends.

## Features

- **Top 10 Insights**: Pre-computed insights highlighting peak congestion penalties, the best/worst days to commute, and seasonality.
- **Interactive Visualizations**: Built with `plotly` to provide responsive, high-quality charts.
- **Responsive Layout**: Designed with Streamlit's wide layout and custom CSS for a premium, dark-mode aesthetic.

## Installation

1. **Clone the repository** (or download the files):
   ```bash
   git clone <your-repo-url>
   cd <repository-directory>
   ```

2. **Set up a Virtual Environment** (Recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Ensure the dataset (`Final_Majestic_to_AIM_jan-2016tomarch-2018.xlsx`) is present in the root directory.
2. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```
3. The dashboard will open automatically in your default web browser at `http://localhost:8501`.

## Insights Derived
1. Long-Term Travel Time Trend
2. Busiest Time of Day
3. Fastest Time of Day
4. Highest Variability
5. Weekday vs. Weekend Traffic
6. Busiest Month (Seasonality)
7. Best Single Day on Record
8. Worst Single Day on Record
9. Peak Congestion Penalty
10. Overall Travel Time Distribution

## Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- Openpyxl
