# 📄 Invoice Processing Agent

[![A2A Compatible](https://img.shields.io/badge/A2A-Compatible-blueviolet)](https://github.com/mateusoliveiradev1/invoice-processing)
[![Payment x402](https://img.shields.io/badge/Payment-x402-gold)](https://nevermined.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

> **Stop approving invoices that don't match your POs. Automate the audit.**

Finance teams waste hours manually cross-referencing invoice PDFs with ERP data, line by line. When a mismatch slips through, it becomes a costly payment dispute. The **Invoice Processing Agent** replaces this entirely with a deterministic Python pipeline.

---

### 💎 Enterprise Features

* **🔢 Deterministic Extraction:** Uses `extract_invoice.py` to pull totals and PO numbers via regex — no LLM guessing on financial figures.
* **📊 Audit Matrix:** Generates a side-by-side table of Extracted vs. ERP Baseline data, instantly flagging discrepancies.
* **🔴 MECE Discrepancy Flags:** Every variance is categorized as Mutually Exclusive and Collectively Exhaustive — no overlapping red flags.
* **🛠️ Resolution SOP:** Outputs a 3-step Standard Operating Procedure for your AP team to act immediately.

---

### 🚀 Installation (A2A Protocol)

```bash
npx skillsadd mateusoliveiradev1/invoice-processing
```

---

<p align="center">
  Developed by <strong>Mateus Oliveira</strong> · <em>Finance Automation & Agent Architecture</em>
</p>
