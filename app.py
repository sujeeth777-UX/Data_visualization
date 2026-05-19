import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# --- Page Configuration ---
st.set_page_config(
    page_title="Uber Travel Time Analysis: Majestic to AIM",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom CSS for Styling ---
st.markdown("""
<style>
    .metric-card {
        background-color: #1e1e2f;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
    .metric-title {
        color: #8b8b9e;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 5px;
    }
    .metric-value {
        color: #ffffff;
        font-size: 32px;
        font-weight: bold;
    }
    .insight-box {
        background-color: #2b2b40;
        border-left: 5px solid #00d2ff;
        padding: 15px;
        border-radius: 5px;
        margin: 15px 0;
        font-size: 16px;
    }
</style>
""", unsafe_allow_html=True)

# --- Data Loading ---
@st.cache_data
def load_data():
    file_path = 'Final_Majestic_to_AIM_jan-2016tomarch-2018.xlsx'
    # Use engine='openpyxl' just in case
    df = pd.read_excel(file_path, engine='openpyxl')
    
    # Preprocessing
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date')
    
    # Feature Engineering
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['Month_Name'] = df['Date'].dt.month_name()
    df['Day_of_Week'] = df['Date'].dt.day_name()
    df['Is_Weekend'] = df['Date'].dt.dayofweek >= 5
    
    # Impute the few missing values with median
    cols_to_fill = ['AM Mean Travel Time (Seconds)', 'Midday Mean Travel Time (Seconds)', 
                    'AM Range - Lower Bound Travel Time (Seconds)', 'AM Range - Upper Bound Travel Time (Seconds)',
                    'Midday Range - Lower Bound Travel Time (Seconds)', 'Midday Range - Upper Bound Travel Time (Seconds)']
    for col in cols_to_fill:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())
            
    return df

df = load_data()

# --- Title and Intro ---
st.title("🚗 Uber Travel Time Analysis")
st.markdown("### Majestic to AIM (Jan 2016 - Mar 2018)")
st.markdown("An in-depth exploratory data analysis of Uber travel times, uncovering 10 critical insights about traffic patterns, congestion penalties, and temporal trends.")
st.markdown("---")

# --- Top Level Metrics ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Total Records</div><div class="metric-value">{len(df)}</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Overall Avg Time</div><div class="metric-value">{int(df["Daily Mean Travel Time (Seconds)"].mean() / 60)} mins</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Busiest Day</div><div class="metric-value">{df.loc[df["Daily Mean Travel Time (Seconds)"].idxmax(), "Date"].strftime("%d %b %Y")}</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="metric-card"><div class="metric-title">Fastest Day</div><div class="metric-value">{df.loc[df["Daily Mean Travel Time (Seconds)"].idxmin(), "Date"].strftime("%d %b %Y")}</div></div>', unsafe_allow_html=True)


# --- Define Time Periods ---
time_periods = {
    'Early Morning': 'Early Morning Mean Travel Time (Seconds)',
    'AM': 'AM Mean Travel Time (Seconds)',
    'Midday': 'Midday Mean Travel Time (Seconds)',
    'PM': 'PM Mean Travel Time (Seconds)',
    'Evening': 'Evening Mean Travel Time (Seconds)'
}

# --- Insights Section ---

st.header("🔍 Top 10 Analytical Insights")

# Insight 1 & 10: Long-term Trend & Distribution
st.subheader("1. Long-Term Travel Time Trend & 10. Overall Distribution")
col_1a, col_1b = st.columns([2, 1])

with col_1a:
    fig1 = px.line(df, x='Date', y='Daily Mean Travel Time (Seconds)', 
                   title='Daily Average Travel Time Over 2 Years',
                   color_discrete_sequence=['#00d2ff'])
    # Add trendline using 30-day rolling average
    df['30_Day_MA'] = df['Daily Mean Travel Time (Seconds)'].rolling(window=30).mean()
    fig1.add_scatter(x=df['Date'], y=df['30_Day_MA'], mode='lines', name='30-Day Moving Average', line=dict(color='#ff2a55', width=3))
    fig1.update_layout(template='plotly_dark')
    st.plotly_chart(fig1, use_container_width=True)

with col_1b:
    fig10 = px.histogram(df, x='Daily Mean Travel Time (Seconds)', nbins=30,
                         title='Distribution of Daily Travel Times',
                         color_discrete_sequence=['#ff2a55'])
    fig10.update_layout(template='plotly_dark')
    st.plotly_chart(fig10, use_container_width=True)

st.markdown("""
<div class="insight-box">
<b>Insight 1 (Long-term Trend):</b> The 30-day moving average (red line) shows that travel times remain relatively stable around 2000-2400 seconds, with occasional extreme spikes. There's a slight seasonal dip mid-year.<br><br>
<b>Insight 10 (Distribution):</b> The travel times are normally distributed around the 2200 seconds (~36 mins) mark. Days requiring more than 2800 seconds (~46 mins) are rare outliers.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Insight 2, 3, 4: Time of Day Comparison
st.subheader("2. Busiest Time of Day | 3. Fastest Time of Day | 4. Highest Variability")

means = {name: df[col].mean() for name, col in time_periods.items()}
time_df = pd.DataFrame(list(means.items()), columns=['Time of Day', 'Average Travel Time (s)'])
# Order the categorical variable
order = ['Early Morning', 'AM', 'Midday', 'PM', 'Evening']
time_df['Time of Day'] = pd.Categorical(time_df['Time of Day'], categories=order, ordered=True)
time_df = time_df.sort_values('Time of Day')

col_2a, col_2b = st.columns(2)

with col_2a:
    fig2 = px.bar(time_df, x='Time of Day', y='Average Travel Time (s)', 
                  title='Average Travel Time by Time of Day',
                  color='Average Travel Time (s)', color_continuous_scale='Turbo')
    fig2.update_layout(template='plotly_dark')
    st.plotly_chart(fig2, use_container_width=True)

with col_2b:
    # Melt the dataframe to boxplot different times
    melted_df = df.melt(id_vars=['Date'], value_vars=list(time_periods.values()), 
                        var_name='Period', value_name='Travel Time (Seconds)')
    # Clean up names
    name_map = {v: k for k, v in time_periods.items()}
    melted_df['Period'] = melted_df['Period'].map(name_map)
    melted_df['Period'] = pd.Categorical(melted_df['Period'], categories=order, ordered=True)
    
    fig4 = px.box(melted_df, x='Period', y='Travel Time (Seconds)', 
                  title='Travel Time Variability (Spread)',
                  color='Period', color_discrete_sequence=px.colors.qualitative.Pastel)
    fig4.update_layout(template='plotly_dark', showlegend=False)
    st.plotly_chart(fig4, use_container_width=True)

st.markdown("""
<div class="insight-box">
<b>Insight 2 (Busiest Time):</b> The <b>PM period</b> is definitively the busiest time of day, experiencing the highest average travel times.<br>
<b>Insight 3 (Fastest Time):</b> <b>Early Morning</b> offers the fastest commutes by a significant margin, taking only about half the time compared to PM peak.<br>
<b>Insight 4 (Highest Variability):</b> The PM and Evening periods have the widest boxplots, indicating that congestion during these hours is highly unpredictable.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Insight 5: Weekday vs Weekend
st.subheader("5. Weekday vs. Weekend Traffic")
col_5a, col_5b = st.columns([1, 2])

weekend_stats = df.groupby('Is_Weekend')['Daily Mean Travel Time (Seconds)'].mean().reset_index()
weekend_stats['Type'] = weekend_stats['Is_Weekend'].map({True: 'Weekend', False: 'Weekday'})

day_stats = df.groupby('Day_of_Week')['Daily Mean Travel Time (Seconds)'].mean().reindex(
    ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']).reset_index()

with col_5a:
    fig5 = px.bar(weekend_stats, x='Type', y='Daily Mean Travel Time (Seconds)', 
                  title='Avg Time: Weekday vs Weekend',
                  color='Type', color_discrete_sequence=['#ff9f43', '#1dd1a1'])
    fig5.update_layout(template='plotly_dark')
    st.plotly_chart(fig5, use_container_width=True)

with col_5b:
    fig5b = px.bar(day_stats, x='Day_of_Week', y='Daily Mean Travel Time (Seconds)',
                   title='Average Travel Time by Day of the Week',
                   color='Daily Mean Travel Time (Seconds)', color_continuous_scale='Plasma')
    fig5b.update_layout(template='plotly_dark')
    st.plotly_chart(fig5b, use_container_width=True)

st.markdown("""
<div class="insight-box">
<b>Insight 5 (Weekday vs Weekend):</b> Contrary to some expectations, average travel times are notably lower on Weekends. When looking at specific days, Friday tends to be slightly higher, while Sunday is consistently the fastest day of the week to commute.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Insight 6 & 9: Seasonality and Year-over-Year
st.subheader("6. Busiest Month (Seasonality) & 9. Year-Over-Year Trends")

# Group by month and year
monthly_yearly = df.groupby(['Year', 'Month', 'Month_Name'])['Daily Mean Travel Time (Seconds)'].mean().reset_index()
# Sort for chronological charting
monthly_yearly = monthly_yearly.sort_values(['Year', 'Month'])

fig6 = px.line(monthly_yearly, x='Month_Name', y='Daily Mean Travel Time (Seconds)', color='Year',
               title='Year-Over-Year Monthly Comparison', markers=True,
               labels={'Month_Name': 'Month'})
# Fix x-axis order
fig6.update_xaxes(categoryorder='array', categoryarray=['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'])
fig6.update_layout(template='plotly_dark')
st.plotly_chart(fig6, use_container_width=True)

st.markdown("""
<div class="insight-box">
<b>Insight 6 (Busiest Month):</b> We observe distinct spikes in specific months (like September/October), possibly correlating with festive seasons, monsoons, or major city events that snarl traffic.<br>
<b>Insight 9 (Year-over-Year):</b> Comparing 2016 and 2017, the overall travel time characteristics remain remarkably similar, though 2017 displays slightly more volatility in the later months.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Insight 7 & 8: Best/Worst Day & Congestion Penalty
st.subheader("7. Best/Worst Single Day & 8. Peak Congestion Penalty")

col_7, col_8 = st.columns(2)

with col_7:
    max_day = df.loc[df['Daily Mean Travel Time (Seconds)'].idxmax()]
    min_day = df.loc[df['Daily Mean Travel Time (Seconds)'].idxmin()]
    
    st.markdown("#### Extreme Commute Days")
    st.markdown(f"**🔴 Worst Day on Record:** {max_day['Date'].strftime('%d %B %Y')} - **{int(max_day['Daily Mean Travel Time (Seconds)']/60)} mins**")
    st.markdown(f"**🟢 Best Day on Record:** {min_day['Date'].strftime('%d %B %Y')} - **{int(min_day['Daily Mean Travel Time (Seconds)']/60)} mins**")
    
    difference = max_day['Daily Mean Travel Time (Seconds)'] - min_day['Daily Mean Travel Time (Seconds)']
    st.info(f"The difference between the best and worst day is a staggering **{int(difference/60)} minutes**!")

with col_8:
    early_mean = df['Early Morning Mean Travel Time (Seconds)'].mean()
    pm_mean = df['PM Mean Travel Time (Seconds)'].mean()
    penalty = ((pm_mean - early_mean) / early_mean) * 100
    
    fig8 = go.Figure(go.Indicator(
        mode = "number+delta",
        value = int(pm_mean / 60),
        title = {"text": "PM Peak Time (mins)<br><span style='font-size:0.8em;color:gray'>vs Early Morning</span>"},
        delta = {'reference': int(early_mean / 60), 'relative': False, 'position' : "bottom", "valueformat": ".0f"},
        domain = {'x': [0, 1], 'y': [0, 1]}
    ))
    fig8.update_layout(template='plotly_dark', height=200)
    st.plotly_chart(fig8, use_container_width=True)
    
st.markdown(f"""
<div class="insight-box">
<b>Insight 7 (Extremes):</b> The absolute worst day for travel required more than double the time compared to the best possible day on this route.<br>
<b>Insight 8 (Congestion Penalty):</b> Commuters face a brutal <b>~{int(penalty)}% congestion penalty</b>. If you travel during the PM peak rather than the Early Morning, your trip will consistently take nearly twice as long.
</div>
""", unsafe_allow_html=True)
