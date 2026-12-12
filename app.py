import streamlit as st
import re
import time
import pandas as pd
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="VERITAS SENTINEL | AI Trust & Audit OS",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://googleapis.com');

.stApp {
    background: radial-gradient(ellipse at top, #1e1b4b 0%, #090d16 55%, #020408 100%);
    color: #f8fafc;
    font-family: 'Space Grotesk', sans-serif;
}

.hero-header {
    font-size: 3.1rem;
    font-weight: 700;
    background: linear-gradient(90deg, #ffffff 0%, #c4b5fd 50%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.15;
    margin-bottom: 6px;
}

.hero-sub {
    color: #94a3b8;
    font-size: 1.05rem;
    margin-bottom: 24px;
}

[data-testid="stMetric"] {
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(139, 92, 246, 0.4);
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.5);
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #8b5cf6 0%, #0ea5e9 100%);
    color: #ffffff;
    font-weight: 700;
    border: none;
    border-radius: 12px;
    padding: 0.7rem 2.2rem;
    font-size: 1rem;
    box-shadow: 0 10px 25px rgba(139, 92, 246, 0.45);
    transition: all 0.3s ease;
}

div.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 14px 35px rgba(56, 189, 248, 0.65);
}

.stTextArea textarea {
    background: rgba(15, 23, 42, 0.8) !important;
    border: 1px solid rgba(139, 92, 246, 0.35) !important;
    border-radius: 14px !important;
    color: #f8fafc !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.9rem !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero-header">🔮 VERITAS SENTINEL OS</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Autonomous AI Verification Firewall — Cross-check LLM outputs against ground-truth enterprise filings.</div>', unsafe_allow_html=True)

def audit_ai_response(source_text, ai_output):
    clean_source = re.sub(r'\s+', ' ', source_text).strip()
    source_sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', clean_source) if len(s.strip()) > 5]
    ai_sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', ai_output.strip()) if len(s.strip()) > 5]
    
    if not source_sentences or not ai_sentences:
        return [], 0, 0, 0

    source_numbers = set(re.findall(r'\d+(?:,\d+)*(?:\.\d+)?%?', clean_source))
    
    results = []
    verified_count = 0
    hallucinated_count = 0

    for claim in ai_sentences:
        corpus = source_sentences + [claim]
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform(corpus)
        similarities = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])[0]
        max_sim = float(max(similarities)) if len(similarities) > 0 else 0.0
        
        claim_numbers = set(re.findall(r'\d+(?:,\d+)*(?:\.\d+)?%?', claim))
        fake_numbers = claim_numbers - source_numbers
        
        if fake_numbers:
            status = "HALLUCINATION: UNVERIFIED METRICS"
            reason = f"Discrepancy detected in figures: {', '.join(fake_numbers)} (Absent from ground-truth source)"
            is_valid = False
            score = 12
            hallucinated_count += 1
        elif max_sim < 0.20:
            status = "HALLUCINATION: UNSUPPORTED CLAIM"
            reason = f"Claim lacks semantic grounding in source filing (Similarity: {round(max_sim*100)}%)"
            is_valid = False
            score = round(max_sim * 100)
            hallucinated_count += 1
        else:
            status = "VERIFIED FACT"
            reason = f"Grounded in ground-truth source ({round(max_sim*100)}% semantic match)"
            is_valid = True
            score = min(99, round(max_sim * 100) + 35)
            verified_count += 1
            
        results.append({
            "Claim": claim[:40] + "...",
            "FullClaim": claim,
            "Status": status,
            "Reason": reason,
            "IsValid": is_valid,
            "Confidence": score
        })

    trust_score = round((verified_count / len(ai_sentences)) * 100)
    return results, trust_score, verified_count, hallucinated_count

SCENARIOS = {
    "📊 Hedge Fund Q4 Financial Audit": {
        "source": """Q4 2026 SOVEREIGN FUND FINANCIAL REPORT:
Total Assets Under Management (AUM) reached $4.2 billion in Q4 2026. 
Net annual return stood at 14.5%, outperforming the benchmark by 3.2%. 
The fund allocated $850 million to AI infrastructure and $400 million to renewable energy.""",
        "ai": """In Q4 2026, the fund achieved $4.2 billion in Total Assets Under Management. 
The net annual return was 28.9%, beating the benchmark by 3.2%. 
Management invested $850 million into AI infrastructure. 
Additionally, the fund acquired a Swiss private bank for $1.5 billion."""
    },
    "⚖️ Corporate M&A Legal Contract Check": {
        "source": """CONFIDENTIAL ACQUISITION AGREEMENT:
Apex Tech Corp agreed to acquire Nova AI Labs for $120 million in cash. 
The deal includes a 24-month lock-in period for the founding engineering team. 
No pending patent lawsuits exist against Nova AI Labs as of December 2026.""",
        "ai": """Apex Tech Corp is acquiring Nova AI Labs for $120 million in cash. 
The founding team has a 60-month lock-in period. 
Nova AI Labs is currently facing 3 major patent lawsuits in California."""
    },
    "✍️ Custom PDF / Manual Audit": {
        "source": "",
        "ai": ""
    }
}

top_col1, top_col2 = st.columns([2, 1])
with top_col1:
    chosen_case = st.selectbox("🎯 Select Audit Preset:", list(SCENARIOS.keys()))
with top_col2:
    uploaded_pdf = st.file_uploader("📂 Upload Ground-Truth PDF", type=["pdf"])

source_text_val = SCENARIOS[chosen_case]["source"]
ai_text_val = SCENARIOS[chosen_case]["ai"]

if uploaded_pdf:
    reader = PdfReader(uploaded_pdf)
    source_text_val = "\n".join([page.extract_text() for page in reader.pages])

tab1, tab2 = st.tabs(["⚡ Split-Screen Audit Workspace", "📄 Full-Screen Document Reader"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**📜 Ground-Truth Source Document**")
        src_in = st.text_area("Source", value=source_text_val, height=200, label_visibility="collapsed", placeholder="Paste official filing or upload PDF...")
    with c2:
        st.markdown("**🤖 AI Agent Summary**")
        ai_in = st.text_area("AI", value=ai_text_val, height=200, label_visibility="collapsed", placeholder="Paste AI-generated summary to verify...")

with tab2:
    st.info("Full-Screen Ground-Truth Viewer:")
    st.write(src_in if src_in else "No source document loaded.")

if st.button("🚀 RUN DEEP NEURAL FACT-CHECK", type="primary"):
    if src_in.strip() and ai_in.strip():
        with st.spinner("🔮 Running Semantic Grounding & Numerical Fact Verification..."):
            time.sleep(0.3)
            results, trust_score, verified, hallucinated = audit_ai_response(src_in, ai_in)
            
        st.markdown("---")
        
        m1, m2, m3 = st.columns(3)
        m1.metric("🛡️ AI Trust Score", f"{trust_score}%", "Safe" if trust_score >= 80 else "High Risk")
        m2.metric("✅ Verified Claims", verified)
        m3.metric("🚨 Hallucinations Blocked", hallucinated)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        chart_col, report_col = st.columns([1, 1.8])
        with chart_col:
            st.markdown("### 📊 Confidence Index")
            df_chart = pd.DataFrame(results)[["Claim", "Confidence"]].set_index("Claim")
            st.bar_chart(df_chart, color="#8b5cf6")
            
        with report_col:
            st.markdown("### 🧾 Forensic Claim-by-Claim Breakdown")
            for item in results:
                if item["IsValid"]:
                    st.success(f"**{item['Status']}** — {item['Reason']}\n\n*\"{item['FullClaim']}\"*")
                else:
                    st.error(f"**{item['Status']}** — {item['Reason']}\n\n*\"{item['FullClaim']}\"*")
    else:
        st.warning("⚠️ Both Ground-Truth Source and AI Agent Summary fields are required.")
