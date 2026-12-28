"""Local-first resume comparison and optional AI coaching."""
import os
import streamlit as st
from src.extraction import read_resume_pdf
from src.matching import compare
from src.advice import generate_advice
from src.report import report_pdf

st.set_page_config(page_title="Resume Skill Profile", page_icon="📄", layout="wide")
st.title("Resume Skill Profile")
st.caption("Compare resume skill mentions with a target job description. Get transparent evidence, not a hiring score.")
st.session_state.setdefault("result", None)
st.session_state.setdefault("advice", None)
st.session_state.setdefault("upload_revision", 0)

with st.sidebar:
    st.header("Optional AI coaching")
    key = st.text_input("OpenAI API key", type="password")
    model = st.text_input("Model", value=os.getenv("CHAT_MODEL", "gpt-4o-mini"))
    consent = st.checkbox("Allow sending only recognized skill lists to OpenAI for coaching. Raw resume text is not sent.")
    st.caption("API usage may incur charges. Comparison and PDF export do not require an API key.")
    if st.button("Reset analysis"):
        st.session_state.upload_revision += 1
        for k in ("result", "advice", "resume", "job"):
            st.session_state.pop(k, None)
        st.rerun()

left, right = st.columns(2)
with left:
    st.subheader("1. Resume")
    pdf = st.file_uploader("PDF resume (optional, max 8 MB)", type=["pdf"], key=f"resume_pdf_{st.session_state.upload_revision}")
    resume_text = st.text_area("Or paste resume text", key="resume", height=230, max_chars=80000)
    if pdf:
        st.caption("When a PDF is selected, its text is used instead of the pasted text.")
with right:
    st.subheader("2. Target role")
    job_text = st.text_area("Paste target job description", key="job", height=275, max_chars=80000)

if st.button("Compare skills", type="primary"):
    try:
        resume = read_resume_pdf(pdf.getvalue()) if pdf else resume_text
        st.session_state.result = compare(resume, job_text)
        st.session_state.advice = None
    except ValueError as exc:
        st.session_state.result = None
        st.session_state.advice = None
        st.error(str(exc))

result = st.session_state.result
if result:
    st.divider()
    st.subheader("Skill evidence")
    a,b,c = st.columns(3)
    a.metric("Recognized in role", len(result.required))
    b.metric("Matched mentions", len(result.matched))
    c.metric("Keyword coverage", f"{result.coverage}%" if result.coverage is not None else "No data")
    st.caption("Coverage measures overlap in a limited skill dictionary. It does not assess experience or suitability.")
    if not result.required:
        st.warning("No supported skills were recognized in the job description. Review the role manually.")
    match, gap, extra = st.columns(3)
    with match:
        st.markdown("**Mentioned in both**")
        st.write(", ".join(result.matched) or "None recognized")
    with gap:
        st.markdown("**Not mentioned — verify**")
        st.write(", ".join(result.missing) or "None recognized")
    with extra:
        st.markdown("**Additional resume mentions**")
        st.write(", ".join(result.additional) or "None recognized")
    if st.button("Generate AI learning guidance", disabled=not (key.strip() and consent and result.required)):
        try:
            with st.spinner("Generating learning recommendations…"):
                st.session_state.advice = generate_advice(key, model, result)
        except Exception:
            st.session_state.advice = None
            st.error("AI coaching unavailable. Check model access, key or connection. Your local analysis still works.")
    advice = st.session_state.advice
    if advice:
        st.subheader("Learning guidance")
        st.write(advice["summary"])
        for heading, field in [("Next steps", "next_steps"), ("Project ideas", "project_ideas"), ("Resume tips", "resume_tips")]:
            st.markdown(f"**{heading}**")
            for item in advice[field]:
                st.write("• " + item)
    st.download_button("Download PDF report", data=report_pdf(result, advice), file_name="resume-skill-profile.pdf", mime="application/pdf")
st.caption("Original application credited to Sahil Shaikh. This version adds local matching and optional coaching.")
