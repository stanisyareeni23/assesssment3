import streamlit as st
st.header("Dash board")
st.subheader("Product details")
col1, col2 = st.columns(2)

with col1:
    st.image("D:/Gen AI task/shoes.jpg")
    st.button("Shoe")
    st.write("Price=500")
    st.image("D:/en AI task/bags.jpg")
    st.button("Bags")
    st.write("Price=500")
with col2:
    st.image("D:/Gen AI task/handbags.jpg")
    st.button("Handbag")
    st.write("Price=500")
    st.image("D:/Gen AI task/shirts.jpg")
    st.button("Shirts")
    st.write("Price=500")

