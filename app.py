
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")

st.title("Grafice date CSV")

if st.button("Toate valorile"):
    st.pyplot(df.plot().figure)

if st.button("Primele 7 valori"):
    st.pyplot(df[["Durata","Puls","Calorii"]].head(7).plot().figure)

if st.button("Ultimele 9 valori"):
    st.pyplot(df[["Durata", "Puls"]].tail(9).plot(marker='^',color=['b','y']).figure)
