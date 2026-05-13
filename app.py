import streamlit as st
from matcher import compute_match_score, find_common_keywords
from utils import read_file

# ── Page config ────────────────────────────────────────────────
st.set_page_config(
    page_title="Resume Matcher",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Semantic Resume Matcher")


st.divider()

# ── Input columns ──────────────────────────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("📋 Job Description")
    jd_input_mode = st.radio("Input mode", ["Paste text", "Upload file"], key="jd_mode", horizontal=True)

    if jd_input_mode == "Paste text":
        jd_text = st.text_area("Paste the job description here", height=300, key="jd_text")
    else:
        jd_file = st.file_uploader("Upload JD (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"], key="jd_file")
        jd_text = read_file(jd_file) if jd_file else ""
        if jd_text:
            st.success(f"✅ Loaded {len(jd_text.split())} words from JD")

with col2:
    st.subheader("📄 Resume")
    resume_input_mode = st.radio("Input mode", ["Paste text", "Upload file"], key="resume_mode", horizontal=True)

    if resume_input_mode == "Paste text":
        resume_text = st.text_area("Paste the resume here", height=300, key="resume_text")
    else:
        resume_file = st.file_uploader("Upload Resume (PDF / DOCX / TXT)", type=["pdf", "docx", "txt"], key="resume_file")
        resume_text = read_file(resume_file) if resume_file else ""
        if resume_text:
            st.success(f"✅ Loaded {len(resume_text.split())} words from Resume")

st.divider()

# ── Match button ───────────────────────────────────────────────
if st.button("Compute Match Score", type="primary", use_container_width=True):

    if not jd_text.strip():
        st.error("Please provide a Job Description.")
    elif not resume_text.strip():
        st.error("Please provide a Resume.")
    else:
        with st.spinner("Computing semantic similarity..."):
            result = compute_match_score(jd_text, resume_text)
            matched_kw, missing_kw = find_common_keywords(jd_text, resume_text)

        # ── Score display ──────────────────────────────────────
        st.subheader(" Results")
        m1, m2, m3 = st.columns(3)

        m1.metric("Match Score", f"{result['score']}%")
        m2.metric("Verdict", result["label"])
        m3.metric("Shared Keywords", len(matched_kw))

        st.progress(result["raw"], text=f"{result['score']}% semantic match")

        st.divider()

        # ── Keyword analysis ───────────────────────────────────
        k1, k2 = st.columns(2)

        with k1:
            st.markdown("**Matched Keywords**")
            if matched_kw:
                st.write(", ".join(f"`{w}`" for w in matched_kw))
            else:
                st.write("No common keywords found.")

        with k2:
            st.markdown("** Missing Keywords (from JD)**")
            if missing_kw:
                st.write(", ".join(f"`{w}`" for w in missing_kw))
            else:
                st.write("All key terms covered!")

        # ── Advice ────────────────────────────────────────────
        st.divider()
        st.subheader("Recommendation")
        if result["raw"] >= 0.75:
            st.success("Strong match! This resume is well-aligned with the job description.")
        elif result["raw"] >= 0.55:
            st.warning("Decent match. Consider tailoring the resume to include missing keywords.")
        elif result["raw"] >= 0.40:
            st.warning("Partial match. Resume needs significant tailoring for this role.")
        else:
            st.error("Poor match. The resume and JD are semantically very different.")