# 🔮 VERITAS SENTINEL OS — Autonomous AI Verification Firewall

[![Live App](https://shields.io🚀_LAUNCH_LIVE_FIREWALL-Streamlit_Cloud-8B5CF6?style=for-the-badge)](https://veritas-sentinel-ai.streamlit.app)
![Python](https://shields.io)
![Data Science](https://shields.io)
![AI Safety](https://shields.io)

**Enterprise AI Trust & Verification Operating System** built with Python, Scikit-Learn, and Streamlit. Engineered for hedge funds, family offices, and enterprise legal teams to cross-check LLM-generated summaries against ground-truth filings—blocking fabricated metrics and semantic hallucinations in real time.

---

## 🌐 Live Interactive Deployment
👉 **[Click Here to Launch VERITAS SENTINEL OS Live](https://veritas-sentinel-ai.streamlit.app)**

---

## 🎯 The Problem & Enterprise Solution
- **The Risk:** Large Language Models (LLMs) frequently hallucinate financial percentages, valuations, or legal clauses when summarizing complex documents, creating severe financial and compliance liabilities.
- **The Solution:** **Veritas Sentinel OS** acts as an automated verification firewall between raw AI outputs and decision-makers, auditing every claim sentence-by-sentence before deployment.

---

## ⚡ Core Technical Capabilities
- **Numerical Discrepancy Shield:** Extracts and cross-verifies financial figures, percentages, and currency valuations against ground-truth documents to flag invented numbers immediately.
- **TF-IDF Semantic Grounding:** Vectorizes source filings and AI claims using `scikit-learn` to compute cosine similarity and generate a real-time **AI Trust Score (%)**.
- **Forensic Audit Dashboard:** Displays an interactive **Claim Confidence Index** bar chart alongside a color-coded, claim-by-claim verification breakdown (`VERIFIED FACT` vs. `HALLUCINATION`).
- **Multi-Format Ground-Truth Ingestion:** Supports direct PDF filing uploads (`pypdf`) with automated text normalization as well as instant enterprise audit presets.

---

## 🏗️ System Architecture
```text
┌─────────────────────────────┐      ┌─────────────────────────────┐
│  Ground-Truth Filing (PDF)  │      │     LLM Generated Output    │
└──────────────┬──────────────┘      └──────────────┬──────────────┘
               │                                    │
               ▼                                    ▼
      [Text Normalizer]                   [Sentence Tokenizer]
               │                                    │
               └─────────────────┬──────────────────┘
                                 ▼
        ┌─────────────────────────────────────────────────┐
        │         DUAL-LAYER VERIFICATION ENGINE          │
        │  1. Numerical Fact-Checker (Regex Set Diff)     │
        │  2. Semantic Grounding (TF-IDF + Cosine Sim)    │
        └────────────────────────┬────────────────────────┘
                                 ▼
        ┌─────────────────────────────────────────────────┐
        │   AI Trust Score (%) + Forensic Audit Report    │
        └─────────────────────────────────────────────────┘
```

---

## 🛠️ Tech Stack
- **Frontend & UI:** Streamlit (Custom VisionOS-Inspired Dark Glassmorphism CSS)
- **Machine Learning & NLP:** Scikit-Learn (`TfidfVectorizer`, `cosine_similarity`)
- **Document Processing:** PyPDF, Regular Expressions (`re`), Pandas

---

## 🚀 Run Locally
```bash
git clone https://github.com
cd veritas-ai-firewall
pip install -r requirements.txt
python -m streamlit run app.py
```
