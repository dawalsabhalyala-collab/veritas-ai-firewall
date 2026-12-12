# 🔮 VERITAS SENTINEL OS — Autonomous AI Verification Firewall

![Python](https://shields.io)
![Scikit-Learn](https://shields.io)
![Streamlit](https://shields.io)
![AI Safety](https://shields.io)

**Enterprise AI Trust & Verification Operating System** built with Python, Scikit-Learn, and Streamlit. Automatically cross-checks LLM-generated summaries against ground-truth financial and legal filings to block fabricated metrics and semantic hallucinations in real time.

---

## ⚡ Core Capabilities
- **Numerical Discrepancy Shield:** Extracts and cross-verifies financial figures, percentages, and valuations against official source filings to catch fabricated metrics.
- **TF-IDF Semantic Grounding:** Computes vector cosine similarity between every AI claim and ground-truth sentences to calculate a real-time **AI Trust Score (%)**.
- **Forensic Audit Dashboard:** Interactive Confidence Index bar chart and claim-by-claim verification breakdown (`Verified` vs. `Hallucinated`).

---

## 🏗️ System Architecture
```text
[Ground-Truth Filing (PDF/Text)] + [LLM Summary] ──▶ [TF-IDF Vectorizer & Numerical Cross-Check] ──▶ [AI Trust Score (%) + Forensic Breakdown]
```

## 🚀 Run Locally
```bash
git clone https://github.com
cd veritas-ai-firewall
pip install -r requirements.txt
python -m streamlit run app.py
```
