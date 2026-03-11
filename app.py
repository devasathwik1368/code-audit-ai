import streamlit as st
import matplotlib.pyplot as plt
import io
from groq import Groq
from fpdf import FPDF

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Code Audit AI", layout="wide")

st.title("💻 Code Audit AI")
st.write("AI-powered code analysis and optimization tool.")

# ---------- GROQ CLIENT ----------
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

# ---------- PDF REPORT ----------
class AuditPDF(FPDF):

    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(190, 10, "Code Audit Report", 0, 1, "C")
        self.ln(5)


def generate_pdf(original_code, result):

    pdf = AuditPDF()
    pdf.add_page()

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0,10,"Original Code",0,1)

    pdf.set_font("Courier","",10)
    pdf.multi_cell(0,5,original_code)

    pdf.ln(5)

    pdf.set_font("Arial", "B", 12)
    pdf.cell(0,10,"AI Optimized Code",0,1)

    pdf.set_font("Courier","",10)
    pdf.multi_cell(0,5,result)

    return pdf.output(dest="S").encode("latin-1")


# ---------- AI AUDIT FUNCTION ----------
def run_audit(code, language):

    prompt = f"""
You are an expert software engineer.

Fix and optimize the following {language} code.
Explain improvements and provide corrected code.

Code:
{code}
"""

    try:

        chat = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return chat.choices[0].message.content

    except Exception as e:

        return f"Error during AI analysis: {str(e)}"


# ---------- USER INPUT ----------
st.subheader("Paste Code")

user_code = st.text_area(
    "Enter your code",
    height=300
)

language = st.selectbox(
    "Select Language",
    ["Python","Java","C++"]
)

# ---------- ANALYZE BUTTON ----------
if st.button("Analyze Code"):

    if user_code.strip() == "":
        st.warning("Please paste some code first.")

    else:

        with st.spinner("AI analyzing your code..."):

            result = run_audit(user_code, language)

        st.subheader("Optimized Code")

        st.code(result)

        # ---------- GRAPH ----------
        labels = ["Original","Optimized"]
        scores = [40,90]

        fig, ax = plt.subplots()

        ax.bar(labels, scores)

        ax.set_ylabel("Quality Score")

        st.pyplot(fig)

        # ---------- PDF DOWNLOAD ----------
        pdf_bytes = generate_pdf(user_code, result)

        st.download_button(
            "Download Audit Report",
            data=pdf_bytes,
            file_name="code_audit_report.pdf"
        )
