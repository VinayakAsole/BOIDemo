# BOI-Presidio Shield 🛡️
### *National Hackathon Winner Edition - Enterprise Data Privacy & Security Suite*

Welcome to the **BOI-Presidio Shield (Hackathon Winner Edition)**! This repository hosts a production-grade, highly optimized interactive cybersecurity prototype designed for national hackathons. It demonstrates how **Microsoft Presidio** solves critical PII exposure, data leakage, and compliance challenges within high-speed banking API channels and datastores (specifically themed under a Bank of India (BOI) scenario).

---

## 🏆 Standout Hackathon Features (Built Brick-by-Brick)

1.  **🌐 Live API Network Tap & Interceptor Gateway**
    *   Simulates an enterprise-level **Reverse Proxy / Middleware Gateway** (like Cloudflare or Apigee).
    *   Toggles a real-time network stream that scrolls incoming REST API JSON payloads containing active customer PII.
    *   Recursively traverses and sanitizes nested JSON payloads on-the-fly, displaying raw vs. sanitized streams side-by-side.
    *   Monitors live system telemetry with dynamic throughput and processing latency graphs!
2.  **🔐 Cryptographic Reversible Tokenization Vault**
    *   Demonstrates production database tokenization. Instead of deleting customer details, it replaces names and emails with session keys (e.g. `[TOKEN_PERSON_4812]`).
    *   Catalogs tokens in a secure in-memory database vault mapping registry.
    *   Equipped with a secure **Auditor Decryption Panel** protected by password authentication (`BOI-ADMIN-2026`) to safely restore vaulted data.
3.  **📊 Column-Level Scrutiny & Executive Compliance Dashboard**
    *   Parses CSV tables column by column using Named Entity Recognition (NER).
    *   Computes interactive compliance ratings (e.g., GDPR ratings) and issues **RBI Compliance Alerts** if sensitive bank fields are left unsecured.
    *   Renders interactive bar charts showing PII concentration per column.
4.  **📷 Scanned Check Bounding Box Redactor**
    *   Pillow-based design draws a realistic digital check (complete with branch logs, signature margins, dates, and MICR codes).
    *   Showcases side-by-side coordinate-based canvas redaction of payee and bank details.
5.  **🎓 Standalone & Integrated Slide Decks**
    *   Includes a beautiful standalone interactive slideshow (`presentation.html`) with smooth slide transitions and keyframe animations, plus an integrated copy inside the app.

---

## ⚡ Quick-Start Guide

### 🧑‍🏫 1. Launch the Animated Presentation (Zero Setup!)
To present the project slides or explain it to others, simply **double-click** the file:
👉 **`presentation.html`**
This opens a stunning presentation in your web browser featuring keyframe animations, slide transitions, keyboard hotkeys, and an embedded PII sandbox simulator.

### 2. Install Python Dependencies
Open your terminal in this directory and execute:
```bash
pip install -r requirements.txt
```

### 3. Launch the operational Gateway Dashboard
Run the Streamlit application using Python's module executor:
```bash
python -m streamlit run app.py
```

### 4. Access the Live SOC Terminal
Open your web browser and navigate to:
👉 **`http://localhost:8501`**

---

## ⚙️ Security Access Credentials (Vault Audits)
*   **Auditor Decryption Password:** `BOI-ADMIN-2026`

---

## 🔧 Deep Tech Architecture

*   **Recursive Traversal:** The proxy interceptor uses a custom DFS tree-crawler to inspect arbitrarily nested JSON API structures, applying Presidio redactions only on text values without altering structural parameters.
*   **Decoupled Vaulting:** In-memory session databases simulate high-speed Redis nodes, securing mapping tuples.
*   **Self-Healing Core:** The application automatically verifies and resolves its NLP spaCy models on first load, eliminating environment setup friction during live hackathon judging.
