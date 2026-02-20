
# Footer with privacy notice
import streamlit as st

st.title("AI Guardian MVP")

st.divider()

st.write("Welcome to the AI Guardian prototype.")

st.markdown("""
<div style='text-align: center; padding: 2rem; background-color: #f8f9fa; border-radius: 10px;'>
    <h4>🔒 Privacy-First Design</h4>
    <p><strong>No data storage.</strong> Messages are analyzed in real-time and immediately discarded.<br>
    Only risk scores are logged. Content is never retained.<br>
    This MVP demonstrates technical capability only. Production use requires legal review and parental consent.</p>
    <p style='color: #6c757d; font-size: 0.9em;'>Built for competition demonstration • Not for commercial use without proper legal safeguards</p>
</div>
""", unsafe_allow_html=True)
