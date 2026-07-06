import streamlit as st
import os
os.makedirs(
    "data/uploaded_files",
    exist_ok=True
)
from pdf_reader import extract_pdf_text

from gemeni_helper import (generate_summary , ask_question)
st.title("👾AI Document Intelligence Platform")

st.write("Upload a PDF and analyze it using AI.")

pdf=st.file_uploader("Upload_PDF",type="pdf")
if pdf:
    save_path = os.path.join( "data/uploaded_files", pdf.name )
    with open(save_path,"wb") as f:
        f.write(pdf.getbuffer())
    text= extract_pdf_text(save_path)

    st.success("PDF Uploaded")
    st.text_area("Content", text[:2000], height=300)

st.subheader("👩🏻‍💻AI Summary")
if st.button("Generate Summary"):
    with st.spinner("Generating Summary..."):
        summary=generate_summary(text)
    st.success("✅Summary Generated")
    st.write(summary)

st.subheader("❓ Ask Questions About Document")
question=st.text_input("Enter your question")
if st.button("Ask AI"):
    if question:
        with st.spinner("Thinking..."):
            answer=ask_question(text,question)
        st.subheader("💡 Answer")

        st.write(answer)