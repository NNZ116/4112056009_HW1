import streamlit as st
import sqlite3
import pandas as pd
import time
import os

DB_PATH = 'aiotdb.db'

st.set_page_config(page_title="ESP32 AIoT Dashboard", layout="wide")
st.title("🌡️ ESP32 Sensor Dashboard")

def load_data():
    if not os.path.exists(DB_PATH):
        return pd.DataFrame()
    try:
        conn = sqlite3.connect(DB_PATH)
        # Verify table exists to prevent errors on rapid startup
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='sensors'")
        if cursor.fetchone() is None:
            conn.close()
            return pd.DataFrame()

        df = pd.read_sql_query("SELECT * FROM sensors ORDER BY id DESC LIMIT 100", conn)
        conn.close()
        return df
    except Exception as e:
        return pd.DataFrame()

placeholder = st.empty()

while True:
    df = load_data()
    with placeholder.container():
        if not df.empty:
            latest = df.iloc[0]
            
            # KPIs
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Temperature (°C)", f"{latest['temperature']} °C")
            col2.metric("Humidity (%)", f"{latest['humidity']} %")
            col3.metric("Device ID", f"{latest['device_id']}")
            col4.metric("RSSI (dBm)", f"{latest['rssi']} dBm")
            
            st.divider()
            
            # Charts side by side
            chart_col1, chart_col2 = st.columns(2)
            
            with chart_col1:
                st.subheader("📈 Temperature History")
                chart_df_temp = df[['timestamp', 'temperature']].copy()
                chart_df_temp = chart_df_temp.set_index('timestamp').iloc[::-1]
                st.line_chart(chart_df_temp, color="#ff4b4b")
                
            with chart_col2:
                st.subheader("💧 Humidity History")
                chart_df_hum = df[['timestamp', 'humidity']].copy()
                chart_df_hum = chart_df_hum.set_index('timestamp').iloc[::-1]
                st.line_chart(chart_df_hum, color="#0068c9")
            
            st.divider()
            
            st.subheader("📋 Recent Data Table")
            st.dataframe(df.head(20), use_container_width=True)
        else:
            st.warning("No data available in sensors table yet. Waiting for ESP32 and Flask...")
            
    time.sleep(2)
