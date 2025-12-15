import streamlit as st
import pandas as pd

df = pd.read_csv("D:/Gen AI task/train.csv")
column = st.selectbox("Choose a column", ["clock_speed", "int_memory"])
st.subheader("Preview")
if column:
    st.bar_chart(df[column])
else if column:
    st.line_chart(df[column])
else column:
    st.table(df[column])