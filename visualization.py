import matplotlib.pyplot as plt
import streamlit as st

def plot_anomalies(df):
    counts = df['risk'].value_counts()
    
    fig, ax = plt.subplots()
    counts.plot(kind='bar', ax=ax)
    
    ax.set_title("Risk Level Distribution")
    ax.set_xlabel("Risk Level")
    ax.set_ylabel("Count")
    
    st.pyplot(fig)