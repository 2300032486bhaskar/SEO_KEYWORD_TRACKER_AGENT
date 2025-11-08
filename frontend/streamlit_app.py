import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="SEO Keyword Tracker", layout="wide")

st.title("🔎 AI-Powered SEO Keyword Tracker Agent")
st.markdown("""
Generate SEO keyword data dynamically using Gemini AI.  
Enter your **business/topic name**, and the agent will create keyword rankings and analyze rank changes.  
Then, you can optionally generate **AI-powered SEO suggestions** with one click.
""")

business_name = st.text_input("Enter your business or topic name (e.g., bakery, digital marketing):")

if st.button("🧩 Generate Keyword Data"):
    if business_name:
        with st.spinner(f"Generating SEO keyword data for '{business_name}'..."):
            response = requests.post("http://127.0.0.1:5000/generate", data={"business_name": business_name})
            if response.status_code == 200:
                result = response.json()
                df = pd.DataFrame(result["data"])
                st.session_state["latest_df"] = df
                st.success(f"✅ Generated SEO keyword dataset for: **{result['topic']}**")
                st.dataframe(df[["keyword", "previous_rank", "current_rank", "change"]])
            else:
                st.error(f"❌ Error: {response.text}")
    else:
        st.warning("Please enter a business/topic name before generating data.")

if "latest_df" in st.session_state:
    df = st.session_state["latest_df"]

    if st.button("🧠 Generate AI Suggestions for All Keywords"):
        with st.spinner("Generating SEO improvement suggestions using Gemini..."):
            response = requests.post("http://127.0.0.1:5000/suggest", json=df.to_dict(orient="records"))
            if response.status_code == 200:
                result = response.json()
                df_suggestions = pd.DataFrame(result)
                st.session_state["suggestions"] = df_suggestions
                st.success("✅ Suggestions generated successfully!")
                st.dataframe(df_suggestions)
            else:
                st.error(f"❌ Error generating suggestions: {response.text}")


st.divider()
st.header("📂 Upload Your Own CSV File")
uploaded_file = st.file_uploader("Upload CSV (keyword, previous_rank, current_rank)", type=["csv"])

if uploaded_file:
    df_upload = pd.read_csv(uploaded_file)
    st.session_state["uploaded_df"] = df_upload
    st.dataframe(df_upload)

    if st.button("🧠 Generate AI Suggestions for Uploaded CSV"):
        with st.spinner("Generating SEO improvement suggestions using Gemini..."):
            response = requests.post("http://127.0.0.1:5000/suggest", json=df_upload.to_dict(orient="records"))
            if response.status_code == 200:
                result = response.json()
                df_result = pd.DataFrame(result)
                st.success("✅ AI Suggestions Generated!")
                st.dataframe(df_result)
                st.session_state["suggestions"] = df_result
            else:
                st.error(f"❌ Error generating suggestions: {response.text}")


if "suggestions" in st.session_state:
    csv = st.session_state["suggestions"].to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download AI Suggestions CSV",
        data=csv,
        file_name="seo_suggestions.csv",
        mime="text/csv"
    )
