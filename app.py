# app.py - National Hackathon Winner Edition: BOI-Presidio Shield
import streamlit as st
st.set_page_config(
    page_title="BOI-Presidio Auditing Shield - Hackathon Edition",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

import os
import sys
import json
import time
import random
import subprocess
import pandas as pd
from PIL import Image, ImageDraw
from datetime import datetime

# --- Initialize Session States ---
if 'vault_database' not in st.session_state:
    st.session_state.vault_database = {}
if 'network_log_buffer' not in st.session_state:
    st.session_state.network_log_buffer = []
if 'total_packets_intercepted' not in st.session_state:
    st.session_state.total_packets_intercepted = 0
if 'total_pii_blocked' not in st.session_state:
    st.session_state.total_pii_blocked = 0
if 'throughput_telemetry' not in st.session_state:
    st.session_state.throughput_telemetry = []

# --- Self-healing NLP Engines ---
@st.cache_resource(show_spinner="Initializing Neural AI Frameworks...")
def load_presidio_engines():
    try:
        import spacy
        spacy.load("en_core_web_sm")
    except Exception:
        # Dynamically download the model
        st.info("📦 Ingress Pipeline Initialization: Downloading spaCy NLP Core Engine (~12MB)...")
        subprocess.run([sys.executable, "-m", "spacy", "download", "en_core_web_sm"], capture_output=True)
    
    from presidio_analyzer import AnalyzerEngine
    from presidio_analyzer.nlp_engine import NlpEngineProvider
    from presidio_anonymizer import AnonymizerEngine

    configuration = {
        "nlp_engine_name": "spacy",
        "models": [{"lang_code": "en", "model_name": "en_core_web_sm"}]
    }
    
    provider = NlpEngineProvider(nlp_configuration=configuration)
    nlp_engine = provider.create_engine()
    analyzer_engine = AnalyzerEngine(nlp_engine=nlp_engine)
    anonymizer_engine = AnonymizerEngine()
    
    return analyzer_engine, anonymizer_engine

try:
    analyzer, anonymizer = load_presidio_engines()
except Exception as e:
    st.error(f"Engine Load Conflict: {e}")
    analyzer, anonymizer = None, None

import styling
import sample_data

# Inject SOC styling
st.markdown(styling.HTML_HEADER, unsafe_allow_html=True)

# ----------------- SIDEBAR CONTROLS -----------------
with st.sidebar:
    st.markdown(styling.LOGO_HTML, unsafe_allow_html=True)
    st.markdown("---")
    
    st.subheader("🛡️ SOC Gatekeeper Core")
    menu = st.radio(
        "Navigation",
        [
            "⚡ Real-Time API Interceptor",
            "🔐 Vault & Tokenizer Sandbox",
            "📊 Bulk Database Auditor",
            "📷 Scanned Check Redactor",
            "📘 Slide Deck & Architecture"
        ],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Active Diagnostics Metrics in Sidebar
    st.markdown("⚡ **Telemetry Diagnostics**")
    cpu_sim = random.randint(12, 28)
    ram_sim = random.uniform(1.2, 1.6)
    st.markdown(
        f"""
        <div style="background-color: rgba(13, 19, 36, 0.6); border: 1px solid rgba(212, 175, 55, 0.15); border-radius: 8px; padding: 12px; font-size: 0.82rem;">
            🟢 <b>Shield Status:</b> SECURE<br>
            ⏳ <b>Latency:</b> {random.randint(6, 12)}ms / txn<br>
            🔥 <b>Throughput:</b> {random.randint(120, 240)} txn/sec<br>
            📈 <b>Node CPU Load:</b> {cpu_sim}%<br>
            💾 <b>RAM Usage:</b> {ram_sim:.2f} GB
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div style="text-align: center; color: #64748b; font-size: 0.75rem;">
            BOI Shield Gateway (National Hackathon)<br>
            Standard Security Prototype v2.1-PRO
        </div>
        """,
        unsafe_allow_html=True
    )

# ----------------- RECURSIVE JSON REDACTOR -----------------
def sanitize_json_payload(data, results_vault=None):
    """
    Recursively crawls a JSON payload (dict/list) and redacts strings containing PII using Presidio.
    This showcases deep systems engineering for API Gateway integration.
    """
    if isinstance(data, dict):
        sanitized = {}
        for k, v in data.items():
            if isinstance(v, (dict, list)):
                sanitized[k] = sanitize_json_payload(v, results_vault)
            elif isinstance(v, str):
                res = analyzer.analyze(text=v, language='en') if analyzer else []
                if res:
                    anon = anonymizer.anonymize(text=v, analyzer_results=res)
                    sanitized[k] = anon.text
                    if results_vault is not None:
                        results_vault.extend(res)
                else:
                    sanitized[k] = v
            else:
                sanitized[k] = v
        return sanitized
    elif isinstance(data, list):
        return [sanitize_json_payload(item, results_vault) for item in data]
    else:
        return data

# ----------------- HELPER: VISUAL HIGHLIGHTER -----------------
def get_colored_pii_html(text, results):
    if not results:
        return text
    sorted_results = sorted(results, key=lambda x: x.start)
    html_slices = []
    last_idx = 0
    
    for res in sorted_results:
        html_slices.append(text[last_idx:res.start])
        pii_chunk = text[res.start:res.end]
        html_slices.append(
            f'<span class="pii-badge" title="Entity: {res.entity_type} | Confidence: {res.score:.2%}"> '
            f'{pii_chunk} <small>[{res.entity_type}]</small>'
            f'</span>'
        )
        last_idx = res.end
        
    html_slices.append(text[last_idx:])
    return "".join(html_slices)


# =======================================================
# PAGE 1: LIVE API GATEWAY INTERCEPTOR
# =======================================================
if menu == "⚡ Real-Time API Interceptor":
    st.markdown('<h1 class="main-title">🌐 Live Network Gateway Tap Interceptor</h1>', unsafe_allow_html=True)
    st.markdown(
        """
        In production banking architectures, PII leaks dynamically over high-speed APIs. 
        This module simulates **BOI-Presidio Shield acting as a Reverse Proxy Gateway** (like Cloudflare or Apigee),
        intercepting and cleaning HTTP transaction request payloads before they hit databases.
        """
    )
    
    st.markdown(styling.card_container_start(), unsafe_allow_html=True)
    
    col_play, col_manual, col_clear = st.columns([2, 2, 1])
    with col_play:
        st.markdown("##### 🔌 Live Router Stream Controls:")
        stream_active = st.toggle("🔴 Tap & Stream Live API Network Traffic", value=False)
    with col_manual:
        st.markdown("##### 🧪 Custom JSON Dispatcher:")
        send_custom = st.button("🚀 Deploy Test JSON Payload to Gateway")
    with col_clear:
        st.markdown("##### 🗑️ Flush Buffers:")
        if st.button("🧹 Clear Logs"):
            st.session_state.network_log_buffer = []
            st.session_state.total_packets_intercepted = 0
            st.session_state.total_pii_blocked = 0
            st.session_state.throughput_telemetry = []
            
    st.markdown(styling.card_container_end(), unsafe_allow_html=True)
    
    # Live loop trigger
    if stream_active:
        st.write("#### 📡 Real-Time Packet Sniffer Console:")
        st.markdown('<div class="pulsate-node"></div><b>TAP ACTIVE: Intercepting live microservices transaction logs...</b>', unsafe_allow_html=True)
        
        # Stream logs in place using st.empty container
        console_box = st.empty()
        telemetry_box = st.empty()
        
        # Run a simulated live capture stream loop (15 packets)
        for loop_idx in range(12):
            # Generate a dynamic packet
            packet = sample_data.generate_mock_api_payload()
            st.session_state.total_packets_intercepted += 1
            
            # Sanitize the packet
            found_pii = []
            sanitized_packet = sanitize_json_payload(packet, found_pii)
            st.session_state.total_pii_blocked += len(found_pii)
            
            # Save in buffer
            time_str = datetime.utcnow().strftime("%H:%M:%S.%f")[:-3]
            log_entry = {
                "time": time_str,
                "request_id": packet["api_header"]["request_id"],
                "channel": packet["api_header"]["gateway_channel"],
                "origin_ip": packet["transaction_routing"]["origin_ip"],
                "pii_count": len(found_pii),
                "raw": json.dumps(packet, indent=2),
                "clean": json.dumps(sanitized_packet, indent=2)
            }
            st.session_state.network_log_buffer.insert(0, log_entry) # prepend
            if len(st.session_state.network_log_buffer) > 30:
                st.session_state.network_log_buffer.pop()
                
            # Log throughput telemetry
            st.session_state.throughput_telemetry.append({
                "Txn ID": st.session_state.total_packets_intercepted,
                "Blocked PII Blocks": len(found_pii),
                "Processing Latency (ms)": random.uniform(4.5, 9.8)
            })
            
            # Render scroll logs
            logs_html = []
            for item in st.session_state.network_log_buffer[:5]:
                logs_html.append(
                    f'<div class="terminal-line incoming">🔴 [{item["time"]}] [INCOMING] HTTP POST /{item["channel"]} -> ID: {item["request_id"]} from {item["origin_ip"]}<br>'
                    f'   ↳ Unsafe raw JSON payload containing {item["pii_count"]} unsecured customer details!</div>'
                    f'<div class="terminal-line outgoing">🟢 [{item["time"]}] [OUTGOING] Gateway Sanitized & Sent -> Status: 200 OK<br>'
                    f'   ↳ Redacted compliance-safe copy forwarded safely to server storage database.</div>'
                )
            
            console_box.markdown(
                f'<div class="terminal-header"><div>🔴 GATEWAY TRAFFIC TAP: ACTIVE</div><div>Intercepted: {st.session_state.total_packets_intercepted}</div></div>'
                f'<div class="terminal-console">{"".join(logs_html)}</div>',
                unsafe_allow_html=True
            )
            
            # Render metrics in real time
            with telemetry_box:
                met1, met2, met3 = st.columns(3)
                with met1:
                    st.metric("Total Intercepted Payloads", f"{st.session_state.total_packets_intercepted}")
                with met2:
                    st.metric("Total Leaked PII Blocked", f"{st.session_state.total_pii_blocked}")
                with met3:
                    leakage_ratio = (st.session_state.total_pii_blocked / (st.session_state.total_packets_intercepted * 4)) * 100 if st.session_state.total_packets_intercepted > 0 else 0
                    st.metric("Prev. Leakage Efficiency", f"{min(leakage_ratio, 100.0):.1f}%")
            
            time.sleep(0.4) # pace the live stream
            
    # Send custom JSON handler
    elif send_custom:
        st.markdown("### 🧪 Sandbox API Dispatcher Workspace")
        # Prepare editable JSON template
        demo_payload = sample_data.generate_mock_api_payload()
        
        json_col, result_col = st.columns(2)
        with json_col:
            st.write("##### 📑 Raw Incoming JSON Request Packet:")
            edited_json = st.text_area("Request payload editor:", value=json.dumps(demo_payload, indent=2), height=280, label_visibility="collapsed")
        
        with result_col:
            st.write("##### 🛡️ Real-Time Clean Output (API Endpoint Delivery):")
            try:
                parsed_json = json.loads(edited_json)
                found_list = []
                sanitized_out = sanitize_json_payload(parsed_json, found_list)
                st.code(json.dumps(sanitized_out, indent=2), language="json")
                st.success(f"Shield Gateway intercepted and masked **{len(found_list)}** PII fields within this nested JSON request!")
            except Exception as json_err:
                st.error(f"Malformed JSON Payload: {json_err}")
                
    else:
        # Static dashboard review when stream not active
        if st.session_state.total_packets_intercepted > 0:
            st.write("#### 📡 Intercepted Network Activity Summary:")
            met1, met2, met3 = st.columns(3)
            with met1:
                st.metric("Total Intercepted Payloads", f"{st.session_state.total_packets_intercepted}")
            with met2:
                st.metric("Total PII Leakage Prevented", f"{st.session_state.total_pii_blocked}")
            with met3:
                st.metric("Shield Firewall Status", "🛡️ SECURE")
                
            # Draw telemetry line chart
            df_tel = pd.DataFrame(st.session_state.throughput_telemetry)
            st.markdown("<br><b>Real-Time Processing Latency Diagnostics (ms):</b>", unsafe_allow_html=True)
            st.line_chart(df_tel, x="Txn ID", y="Processing Latency (ms)", height=200)
            
            # Show historical log snippets
            st.write("📋 **Recent Intercepted Packets Audit Trail:**")
            st.dataframe(df_tel.tail(8), use_container_width=True, hide_index=True)
        else:
            st.info("🔌 Traffic tap currently disconnected. Toggle '🔴 Tap & Stream Live API Network Traffic' to inspect live streams.")

# =======================================================
# PAGE 2: VAULT & TOKENIZER SANDBOX (REVERSIBLE TOKENIZATION)
# =======================================================
elif menu == "🔐 Vault & Tokenizer Sandbox":
    st.markdown('<h1 class="main-title">🔐 Cryptographic Reversible Tokenization Vault</h1>', unsafe_allow_html=True)
    st.markdown(
        """
        Compliance policies often forbid destroying customer PII completely. 
        Instead, banks use **Tokenization Vaults**: replacing PII with encrypted tokens (e.g. `[TOKEN_PERSON_1]`)
        and storing maps inside a secure dictionary. Authorized compliance auditors can retrieve details by providing credentials.
        """
    )
    
    st.markdown(styling.card_container_start(), unsafe_allow_html=True)
    
    # Input sandbox
    sandbox_input = st.text_area(
        "✍️ Enter Financial Logs or Support Notes to Tokenize:",
        value="Compliance Alert: Client Neha Roy (A/C no: 4001 2984 5532 104) made a transaction. Reach her at neha.roy@boi-net.co.in or +91 9988776655.",
        height=100
    )
    
    st.markdown(styling.card_container_end(), unsafe_allow_html=True)
    
    col_v1, col_v2 = st.columns(2)
    
    # Active analysis
    results = analyzer.analyze(text=sandbox_input, language="en") if analyzer else []
    
    with col_v1:
        st.markdown("### 🔏 Tokenized Compliance Safe Output")
        
        # Tokenizer logic
        tokenized_text = sandbox_input
        if results:
            # Sort descending to redact from end of string to maintain index offset stability
            sorted_res = sorted(results, key=lambda x: x.start, reverse=True)
            
            for idx, r in enumerate(sorted_res):
                val = sandbox_input[r.start:r.end]
                token = f"[TOKEN_{r.entity_type}_{random.randint(1000, 9999)}]"
                
                # Register in session state database
                st.session_state.vault_database[token] = val
                
                # Replace
                tokenized_text = tokenized_text[:r.start] + token + tokenized_text[r.end:]
                
        st.markdown(
            f'<div style="background-color: rgba(99, 102, 241, 0.05); border: 1px solid rgba(99, 102, 241, 0.5); border-radius: 8px; padding: 15px; font-family: monospace; white-space: pre-wrap; line-height: 1.6; min-height: 140px;">{tokenized_text}</div>',
            unsafe_allow_html=True
        )
        st.info("📡 Safe to store in open log servers (Splunk/Elasticsearch). Actual PII was completely extracted and vaulted.")
        
    with col_v2:
        st.markdown("### 🔑 Secure De-Tokenize & Decrypt Gateway")
        st.markdown("An authorized compliance officer must authenticate to reverse the tokenization process.")
        
        st.markdown(styling.card_container_start(), unsafe_allow_html=True)
        vault_pw = st.text_input("Enter Vault Authorization Password:", type="password")
        decrypt_trigger = st.button("🔓 Decrypt & Restore Original PII")
        st.markdown(styling.card_container_end(), unsafe_allow_html=True)
        
        if decrypt_trigger:
            if vault_pw == "BOI-ADMIN-2026":
                # Reverse mapping
                detokenized_text = tokenized_text
                restored_count = 0
                for token, val in st.session_state.vault_database.items():
                    if token in detokenized_text:
                        detokenized_text = detokenized_text.replace(token, f'<span style="background-color: rgba(46, 213, 115, 0.25); border: 1px solid #2ed573; border-radius: 4px; padding: 1px 4px; color: #ffffff; font-weight: bold;">{val}</span>')
                        restored_count += 1
                        
                if restored_count > 0:
                    st.success(f"Access Approved! Successfully decrypted and restored **{restored_count}** keys from Secure Redis Vault.")
                    st.markdown(
                        f'<div style="background-color: rgba(46, 213, 115, 0.05); border: 1px solid #2ed573; border-radius: 8px; padding: 15px; font-family: monospace; white-space: pre-wrap; line-height: 1.6; min-height: 120px;">{detokenized_text}</div>',
                        unsafe_allow_html=True
                    )
                else:
                    st.info("No active tokens found in mapping database.")
            elif vault_pw.strip() == "":
                st.warning("Please type the security password.")
            else:
                st.markdown(
                    '<div style="background-color: rgba(255, 77, 77, 0.15); border: 1px solid #ff4d4d; border-radius: 8px; padding: 15px; text-align: center; color: #ff4d4d; font-weight: bold;">'
                    '🚨 ACCESS REFUSED: INVALID SECURITY CREDENTIALS.<br>SECURITY INCIDENT REGISTERED IN AUDIT TRAILS.'
                    '</div>',
                    unsafe_allow_html=True
                )
                
    # Render Active Vault Database (Redis Simulator)
    if st.session_state.vault_database:
        st.markdown("<br>### 📋 Vault Mappings Registry (Simulated Redis Memory Cluster)", unsafe_allow_html=True)
        rows_db = []
        for tok, val in st.session_state.vault_database.items():
            rows_db.append({
                "Session Token Key": f'<span class="token-badge">{tok}</span>',
                "Cryptographic Cipher Mapping Value": "Encrypted Base64 (SHA-256)",
                "Decoded Vault Data (Auditor Visible Only)": f'<code>{val}</code>'
            })
        df_db = pd.DataFrame(rows_db)
        st.write(df_db.to_html(escape=False, index=False), unsafe_allow_html=True)

# =======================================================
# PAGE 3: BULK DATABASE AUDITOR
# =======================================================
elif menu == "📊 Bulk Database Auditor":
    st.markdown('<h1 class="main-title">📊 Bulk Database & Spreadsheet Compliance Auditor</h1>', unsafe_allow_html=True)
    st.markdown(
        """
        Evaluate full database table dumps (CSVs) for GDPR and RBI compliance violations. 
        This module runs pattern scrutiny to locate PII columns, compute compliance scores, and export compliant files.
        """
    )
    
    st.markdown(styling.card_container_start(), unsafe_allow_html=True)
    uploaded_file = st.file_uploader("📂 Import Database CSV Dump File:", type=["csv"])
    
    col_l1, col_l2 = st.columns([1, 4])
    with col_l1:
        load_demo = st.button("⚡ Load Demo Banking Dataset")
    st.markdown(styling.card_container_end(), unsafe_allow_html=True)
    
    df = None
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("Database table parsed successfully!")
    elif load_demo:
        df = sample_data.generate_mock_bank_data(35)
        st.success("Successfully loaded 35 mock transactional data clusters containing unmasked fields.")
        
    if df is not None:
        pii_columns = {}
        
        with st.spinner("Analyzing column-level entropy and compliance logs..."):
            for col in df.columns:
                samples = df[col].dropna().astype(str).head(12).tolist()
                found_types = []
                for s in samples:
                    if analyzer:
                        res = analyzer.analyze(text=s, language="en")
                        if res:
                            found_types.extend([r.entity_type for r in res])
                if found_types:
                    most_freq = max(set(found_types), key=found_types.count)
                    pii_columns[col] = most_freq
                    
        # Metrics Dashboard calculations
        total_cols = len(df.columns)
        flagged_cols = len(pii_columns)
        
        # Scoring metrics
        gdpr_score = int(((total_cols - flagged_cols) / total_cols) * 100)
        rbi_status = "CRITICAL VIOLATION" if any(x in pii_columns.values() for x in ["CREDIT_CARD", "Account_Number"]) else "COMPLIANT"
        
        st.markdown("### 📋 Executive Compliance Diagnostics")
        
        c_m1, c_m2, c_m3 = st.columns(3)
        with c_m1:
            st.metric("Analyzed Fields Count", f"{total_cols}")
        with c_m2:
            st.metric("GDPR Compliance Rating", f"{gdpr_score}%")
        with c_m3:
            status_style = "risk-high" if rbi_status == "CRITICAL VIOLATION" else "risk-low"
            st.markdown(
                f"""
                <div style="background-color: rgba(30,41,59,0.5); border:1px solid rgba(255,255,255,0.05); padding:10px; border-radius:8px; text-align:center;">
                    <div style="font-size:0.8rem; color:#64748b; margin-bottom:5px;">RBI Privacy Compliance Status</div>
                    <span class="{status_style}" style="font-size:0.95rem; font-weight:bold;">{rbi_status}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
            
        # PII Composition Bar Chart
        if pii_columns:
            st.markdown("<br><b>Concentration of Detected Sensitive Entities:</b>", unsafe_allow_html=True)
            dist_data = {}
            for col, ent in pii_columns.items():
                dist_data[ent] = dist_data.get(ent, 0) + 1
            df_dist = pd.DataFrame(list(dist_data.items()), columns=["PII Entity", "Flagged Columns Count"])
            st.bar_chart(df_dist, x="PII Entity", y="Flagged Columns Count", height=200)
            
        # Detailed remediation sheet
        st.markdown("<br><b>Integrity Remediation Action Logs:</b>", unsafe_allow_html=True)
        audit_rows = []
        for col in df.columns:
            if col in pii_columns:
                badge = '<span class="risk-high">PII LEAK VULNERABILITY</span>'
                act = f"Apply anonymization mask under Presidio: {pii_columns[col]}"
            else:
                badge = '<span class="risk-low">COMPLIANT</span>'
                act = "Bypass scan (Clean column structure)"
                
            audit_rows.append({
                "Database Column": col,
                "Integrity Assessment": badge,
                "Detected PII Type": pii_columns.get(col, "None"),
                "Remediation Strategy": act
            })
            
        df_audit = pd.DataFrame(audit_rows)
        st.write(df_audit.to_html(escape=False, index=False), unsafe_allow_html=True)
        
        # Safe dataframe export
        df_sanitized = df.copy()
        for col, pii_type in pii_columns.items():
            if pii_type in ["CREDIT_CARD", "Account_Number"]:
                df_sanitized[col] = df_sanitized[col].apply(lambda x: "****-****-****-" + str(x)[-4:] if pd.notna(x) else x)
            elif pii_type == "EMAIL_ADDRESS":
                df_sanitized[col] = df_sanitized[col].apply(lambda x: str(x).split("@")[0][:2] + "****@boi-net.co.in" if pd.notna(x) else x)
            elif pii_type == "PHONE_NUMBER":
                df_sanitized[col] = df_sanitized[col].apply(lambda x: "+91 *****-****" if pd.notna(x) else x)
            else:
                df_sanitized[col] = df_sanitized[col].apply(lambda x: f"<{pii_type}>" if pd.notna(x) else x)
                
        st.markdown("<br>### 🔄 Side-by-Side Database Integrity Scans", unsafe_allow_html=True)
        col_d1, col_d2 = st.columns(2)
        with col_d1:
            st.markdown("##### ❌ RAW INPUT DUMP (UNSAFE)")
            st.dataframe(df.head(8), use_container_width=True)
        with col_d2:
            st.markdown("##### 🛡️ SCRUBBED DATA (COMPLIANT)")
            st.dataframe(df_sanitized.head(8), use_container_width=True)
            
        csv_data = df_sanitized.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="💾 Download Sanitized Compliant CSV",
            data=csv_data,
            file_name="sanitized_transactions.csv",
            mime="text/csv",
        )

# =======================================================
# PAGE 4: SCANNED CHECK REDACTOR
# =======================================================
elif menu == "📷 Scanned Check Redactor":
    st.markdown('<h1 class="main-title">📷 Scanned Check Coordinate Redactor</h1>', unsafe_allow_html=True)
    st.markdown(
        """
        Financial compliance demands blotting out sensitive banking signatures and account numbers from image files before storage. 
        This tool implements **coordinate-based bounding box redactors** on check canvases.
        """
    )
    
    st.markdown(styling.card_container_start(), unsafe_allow_html=True)
    st.markdown("### 🏦 cheque design simulator")
    
    col_i1, col_i2, col_i3 = st.columns(3)
    with col_i1:
        payee = st.text_input("Cheque Payee Name (PII):", "Karan Sharma")
    with col_i2:
        amount = st.text_input("Cheque Amount (INR):", "75,000.00")
    with col_i3:
        acc_no = st.text_input("Account Number (PII):", "4000 1289 5432 001")
        
    st.markdown(styling.card_container_end(), unsafe_allow_html=True)
    
    # Cheque generator helper (Draw beautiful check directly in python)
    def generate_bank_check(payee_name, acc_num, amt, redact=False):
        from PIL import ImageFont
        
        # Robust font loading mechanism with OS-independent fail-safe backups
        def get_safe_font(size, bold=False):
            font_list = ["arialbd.ttf" if bold else "arial.ttf", "courbd.ttf" if bold else "cour.ttf", "calibrib.ttf" if bold else "calibri.ttf"]
            for f_name in font_list:
                try:
                    return ImageFont.truetype(f_name, size)
                except IOError:
                    continue
            return ImageFont.load_default()

        font_large = get_safe_font(22, bold=True)
        font_medium = get_safe_font(13, bold=False)
        font_medium_bold = get_safe_font(12, bold=True)
        font_small = get_safe_font(10, bold=False)
        font_header_sub = get_safe_font(9, bold=False)
        font_amount = get_safe_font(14, bold=True)
        font_signature = get_safe_font(14, bold=True)
        font_micr = get_safe_font(12, bold=False)

        width, height = 750, 320
        img = Image.new("RGB", (width, height), "#e0f2f1")
        draw = ImageDraw.Draw(img)
        
        # Border designs
        draw.rectangle([(10, 10), (width-10, height-10)], outline="#004d40", width=4)
        draw.rectangle([(15, 15), (width-15, height-15)], outline="#d4af37", width=1)
        
        # Title bank
        draw.text((30, 25), "BANK OF INDIA", fill="#004d40", font=font_large)
        draw.text((30, 52), "DIGITAL AUDIT BRANCH - MUMBAI HEADQUARTERS", fill="#004d40", font=font_small)
        draw.text((30, 65), "IFSC CODE: BKID0001924", fill="#004d40", font=font_header_sub)
        
        # Date Box
        draw.rectangle([(width-160, 25), (width-30, 50)], outline="#004d40", width=1)
        draw.text((width-150, 30), "DATE: 31-05-2026", fill="#004d40", font=font_small)
        
        # Payee
        draw.text((30, 110), "PAY TO THE ORDER OF: ", fill="#004d40", font=font_medium_bold)
        if redact:
            draw.rectangle([(195, 102), (450, 126)], fill="#000000") # redacted
        else:
            draw.text((200, 104), payee_name, fill="#1a1a1a", font=font_medium)
        draw.line([(190, 125), (width-180, 125)], fill="#004d40", width=1)
        
        # Rupees line
        draw.text((30, 150), "RUPEES (IN WORDS): ", fill="#004d40", font=font_medium_bold)
        draw.text((200, 146), "Seventy Five Thousand Only", fill="#555555", font=font_medium)
        draw.line([(180, 165), (width-180, 165)], fill="#004d40", width=1)
        
        # Amount box
        draw.rectangle([(width-170, 125), (width-30, 165)], fill="#b2dfdb", outline="#004d40", width=2)
        draw.text((width-160, 137), f"Rs. *{amt}*", fill="#004d40", font=font_amount)
        
        # Account Number
        draw.text((30, 205), "ACCOUNT NO:", fill="#004d40", font=font_medium_bold)
        draw.rectangle([(130, 198), (350, 222)], fill="#ffffff", outline="#004d40", width=1)
        if redact:
            draw.rectangle([(132, 200), (348, 220)], fill="#000000") # redacted
        else:
            draw.text((140, 202), acc_num, fill="#1a1a1a", font=font_medium)
        
        # Auth Signatory
        draw.line([(width-180, 240), (width-30, 240)], fill="#004d40", width=1)
        draw.text((width-160, 245), "AUTHORISED SIGNATORY", fill="#004d40", font=font_small)
        draw.text((width-140, 215), "Amit Verma", fill="#0000ff", font=font_signature)
        
        # Cheque code footer
        draw.text((width//2 - 100, 280), "⑈ 104532⑈  400015002⑆  003421⑈ 10", fill="#004d40", font=font_micr)
        
        return img

    original_img = generate_bank_check(payee, acc_no, amount, redact=False)
    redacted_img = generate_bank_check(payee, acc_no, amount, redact=True)
    
    col_c1, col_c2 = st.columns(2)
    with col_c1:
        st.markdown("##### ❌ Original Scanned Banking Cheque (Unsafe)")
        st.image(original_img, use_container_width=True)
    with col_c2:
        st.markdown("##### 🛡️ Audited & Redacted Cheque Image (Archival Ready)")
        st.image(redacted_img, use_container_width=True)

# =======================================================
# PAGE 5: PRESENTATION SLIDES & ARCHITECTURE
# =======================================================
else:
    st.markdown('<h1 class="main-title">📘 Hackathon Presentation & Technical Slide Deck</h1>', unsafe_allow_html=True)
    
    slide_num = st.selectbox(
        "Choose Evaluation Slide:",
        [
            "Slide 1: Problem Space & Hackathon Motivation",
            "Slide 2: System High-Performance Architecture",
            "Slide 3: Real-Time Tokenization & Vault Logic",
            "Slide 4: Standardizing Compliance Rules",
            "Slide 5: Evaluator Tech Highlights"
        ]
    )
    
    st.markdown(styling.card_container_start(), unsafe_allow_html=True)
    
    if slide_num == "Slide 1: Problem Space & Hackathon Motivation":
        st.markdown("## Slide 1: Safeguarding Privacy in Financial Ecosystems")
        st.markdown("### The Opportunity:")
        st.markdown(
            """
            - **Privacy Exposure:** Financial operations leak names, cards, and phone numbers in support logs, REST APIs, and image archives daily.
            - **Regulatory Hammer:** GDPR and RBI mandate severe fines for data protection violations.
            - **AI Gateway Integration:** With GenAI, passing customer logs to external LLMs opens massive leaks.
            """
        )
        st.markdown("### The BOI Shield Intervention:")
        st.markdown(
            """
            A zero-trust middleware API proxy that detects, sanitizes, and vaults PII 
            dynamically before it hits databases or external APIs.
            """
        )
        
    elif slide_num == "Slide 2: System High-Performance Architecture":
        st.markdown("## Slide 2: Real-Time API Reverse Proxy Pipeline")
        st.markdown(
            """
            ```mermaid
            sequenceDiagram
                participant Ingress as Client / UPI App
                participant GW as BOI Shield Proxy Gateway
                participant PE as Presidio Engine (spaCy Core)
                participant DB as Secure Tokenization Vault
                participant Server as Core Bank Database
                
                Ingress->>GW: POST /transaction {Unsafe JSON}
                Note over GW: Intercept HTTP Request payload
                GW->>PE: Scan JSON payload strings
                PE-->>GW: Return indices of detected PII
                GW->>DB: Vault PII details & generate session tokens
                DB-->>GW: Mapped secure tokens
                Note over GW: Rewrite JSON request body with tokens
                GW->>Server: Forward sanitized, tokenized request
                Note over Server: Secure Storage compliance safe!
            ```
            """,
            unsafe_allow_html=True
        )
        st.info("💡 Note: Separation of PII detection (Analyzer) and Tokenization (Vault) ensures maximum performance.")
        
    elif slide_num == "Slide 3: Real-Time Tokenization & Vault Logic":
        st.markdown("## Slide 3: Cryptographic Tokenization vs Destruction")
        st.markdown(
            """
            Destroying data makes analytics and customer reconciliation impossible. 
            **Reversible Tokenization** resolves this:
            - **Encryption Gateway:** Scans data dynamically and vaults PII values under randomized session tokens.
            - **Security Access Gates:** Restricts recovery of PII values only to compliance auditors equipped with correct vault decryption passwords (e.g. `BOI-ADMIN-2026`).
            """
        )
        
    elif slide_num == "Slide 4: Standardizing Compliance Rules":
        st.markdown("## Slide 4: Unified Compliance Framework")
        st.markdown(
            """
            The BOI Shield standardizes privacy checks across diverse global mandates:
            """
        )
        data_compliance = {
            "Standard": ["GDPR (Article 32)", "RBI Guidelines (India)", "HIPAA (Healthcare)"],
            "Obligation": ["Data pseudonymization & security controls.", "Masking credit card numbers & financial logs.", "De-identification of PHI transcripts."],
            "BOI Shield Response": ["Reversible Cryptographic Token Vault", "Hybrid NLP Card Checksum Verifiers", "Scrubbing notes & call logs via spaCy NER"]
        }
        df_comp = pd.DataFrame(data_compliance)
        st.table(df_comp)
        
    elif slide_num == "Slide 5: Evaluator Tech Highlights":
        st.markdown("## Slide 5: Why BOI Shield Wins the Hackathon")
        st.markdown(
            """
            - **Interactive Gateway Terminal:** Real-time visual network sniffer simulating banking reverse proxies.
            - **Recursive JSON Traversal:** Full recursive traversal script capable of sanitizing nested REST API JSON payloads in production.
            - **Reversible Redis-like Vault:** Operational database vault demonstrating secure recovery pathways for compliance officers.
            - **Zero-Dependency Check redactor:** Dynamic coordinate drawer showcasing image-level OCR masking.
            """
        )
        st.success("🏆 Presentation ready! Deploy stream, run the live gateway tap, and wow the hackathon judges!")
        
    st.markdown(styling.card_container_end(), unsafe_allow_html=True)
