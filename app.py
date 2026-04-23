import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest
import matplotlib.pyplot as plt

st.set_page_config(page_title="Anomaly Detection System", layout="wide")

st.title("🔐 Anomaly Detection & Risk Analysis System")

# ✅ FIX: define uploaded_file FIRST
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    # Load dataset
    df = pd.read_csv(uploaded_file)

    st.subheader("📊 Dataset Preview")
    st.write(df.head())

    # Select numeric columns only
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns

    if len(numeric_cols) == 0:
        st.error("No numeric columns found in dataset!")
    else:
        st.subheader("⚙️ Select Feature for Analysis")
        feature = st.selectbox("Choose column", numeric_cols)

        # Prepare data
        X = df[[feature]]

        # Apply Isolation Forest
        model = IsolationForest(contamination=0.05, random_state=42)
        df['Anomaly'] = model.fit_predict(X)

        # Convert labels
        df['Anomaly'] = df['Anomaly'].map({1: "Normal", -1: "Anomaly"})

        # Show results
        st.subheader("🔍 Detection Results")
        st.write(df)

        # Count anomalies
        anomaly_count = df[df['Anomaly'] == "Anomaly"].shape[0]
        total = df.shape[0]

        st.subheader("⚠️ Risk Analysis")
        st.write(f"Total Records: {total}")
        st.write(f"Anomalies Detected: {anomaly_count}")

        risk_percent = (anomaly_count / total) * 100
        st.write(f"Risk Level: {risk_percent:.2f}%")

        # Risk level message
        if risk_percent < 5:
            st.success("Low Risk")
        elif risk_percent < 15:
            st.warning("Medium Risk")
        else:
            st.error("High Risk 🚨")

        # 📈 Visualization
        st.subheader("📈 Visualization")

        fig, ax = plt.subplots()
        ax.scatter(df.index, df[feature], 
                   c=(df['Anomaly'] == "Anomaly"))
        ax.set_xlabel("Index")
        ax.set_ylabel(feature)
        ax.set_title("Anomaly Detection")

        st.pyplot(fig)

else:
    st.info("Please upload a CSV file to start analysis.")