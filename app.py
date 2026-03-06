import streamlit as st
import random
import re

# Paste all your constants here: OPENINGS, INTROS, SERVICES, APPROACHES, NEXT_STEPS, RESULT_EXAMPLES
# ... (copy from your script)

# Your functions: detect_service, extract_keywords, build_cover_letter (unchanged)
# ... (copy them)

st.markdown("⚡ **Upwork Cover Letter Generator**")
st.caption("Fill details below for instant professional letters — no API needed.")

# Job Details
st.subheader("Job Details")
col1, col2 = st.columns(2)
client_name = col1.text_input("Client Name", placeholder="e.g. Kamal, Sarah...")
service = col2.text_input("Service/Niche", placeholder="e.g. Google Ads, SEO...")
job_post = st.text_area("Job Post/Description *", height=150, placeholder="Paste Upwork job here...")

# Links
st.subheader("Your Links (optional)")
portfolio = st.text_input("Portfolio URL", placeholder="https://yourportfolio.com")
drive_url = st.text_input("Drive/Video Link", placeholder="https://drive.google.com/...")

# Style
st.subheader("Tone & Style")
col3, col4, col5 = st.columns(3)
tone = col3.selectbox("Tone", ["Confident & Direct", "Friendly & Warm", "Professional", "Bold & Punchy"])
length = col4.selectbox("Length", ["Very Short (~80 words)", "Short (~120 words)", "Medium (~180 words)"])
include_results = col5.checkbox("Include Results Example?", value=True)

if st.button("Generate Cover Letter →", type="primary"):
    if not job_post.strip():
        st.error("Paste job description first.")
    else:
        letter = build_cover_letter(client_name, job_post, service, portfolio, drive_url, tone, length, include_results)
        st.markdown("### ✦ Generated Letter")
        st.code(letter, language="text")  # Auto-copy button in browser
        st.caption(f"**{len(letter.split())} words · {len(letter)} chars**")
        st.download_button("📥 Download TXT", letter, "cover_letter.txt")

# Sidebar for regenerate tip
with st.sidebar:
    st.info("💡 Push to GitHub & deploy on streamlit.io/cloud for public URL!")
