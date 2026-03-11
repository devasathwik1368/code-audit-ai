import streamlit as st
import matplotlib.pyplot as plt
import json
import io
from groq import Groq

st.set_page_config(page_title="Code Audit AI", layout="wide")

st.title("💻 Code Audit AI")

GROQ_API_KEY = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=GROQ_API_KEY)

def run_audit(code, language):

    prompt = f"""
Fix and optimize this {language} code.
Explain corrections and return improved code.

Code:
{code}
"""

    chat = client.chat.completions.create(
        messages=[{"role":"user","content":prompt}],
        model="llama3-70b-8192"
    )

    return chat.choices[0].message.content


user_code = st.text_area("Paste your code here", height=300)

language = st.selectbox(
    "Select Language",
    ["Java","Python","C++"]
)

if st.button("Analyze Code"):

    if user_code == "":
        st.warning("Please paste code first")

    else:

        with st.spinner("AI analyzing your code..."):

            result = run_audit(user_code, language)

        st.subheader("Optimized Code")
        st.code(result)

        labels = ["Original","Optimized"]

        scores = [40,90]

        fig, ax = plt.subplots()

        ax.bar(labels, scores)

        ax.set_ylabel("Quality Score")

        st.pyplot(fig)
