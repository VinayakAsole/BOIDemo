# styling.py - Upgraded Cyber-Security SOC theme styling for BOI-Presidio Shield

HTML_HEADER = """
<style>
/* Load premium google fonts */
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;700&family=Outfit:wght@300;400;600;800&family=Plus+Jakarta+Sans:wght@300;400;500;700&display=swap');

/* Main Body & Theme Colors */
html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    background: radial-gradient(circle at 50% 50%, rgb(10, 15, 30) 0%, rgb(5, 8, 16) 100%) !important;
    color: #e2e8f0 !important;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background-color: rgb(7, 10, 22) !important;
    border-right: 1px solid rgba(212, 175, 55, 0.2) !important;
    box-shadow: 5px 0 25px rgba(0, 0, 0, 0.6) !important;
}

section[data-testid="stSidebar"] .stMarkdown h1, 
section[data-testid="stSidebar"] .stMarkdown h2,
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: #d4af37 !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 800 !important;
    letter-spacing: 0.5px !important;
}

/* Main Headers - Glowing Gradients */
h1, h2, h3, .main-title {
    font-family: 'Outfit', sans-serif !important;
    font-weight: 800 !important;
    background: linear-gradient(135deg, #ffffff 40%, #d4af37 100%) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    letter-spacing: -0.5px !important;
    text-shadow: 0 0 30px rgba(212, 175, 55, 0.1) !important;
}

/* Premium SOC Glassmorphism Cards */
.card {
    background: rgba(13, 19, 36, 0.65) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.06) !important;
    border-radius: 16px !important;
    padding: 24px !important;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.45) !important;
    margin-bottom: 24px !important;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
    position: relative;
    overflow: hidden;
}

.card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 4px;
    height: 100%;
    background: linear-gradient(to bottom, #d4af37, transparent);
    opacity: 0.6;
}

.card:hover {
    transform: translateY(-3px) !important;
    border: 1px solid rgba(212, 175, 55, 0.25) !important;
    box-shadow: 0 15px 45px rgba(212, 175, 55, 0.08) !important;
}

/* Glowing Telemetry Labels & Badges */
.gold-accent {
    color: #d4af37 !important;
    font-weight: 700 !important;
}

.risk-high {
    color: #ff4d4d !important;
    background-color: rgba(255, 77, 77, 0.12) !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    border: 1px solid rgba(255, 77, 77, 0.25) !important;
    font-size: 0.85rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    box-shadow: 0 0 10px rgba(255, 77, 77, 0.1);
}

.risk-medium {
    color: #ffa502 !important;
    background-color: rgba(255, 165, 2, 0.12) !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    border: 1px solid rgba(255, 165, 2, 0.25) !important;
    font-size: 0.85rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.risk-low {
    color: #2ed573 !important;
    background-color: rgba(46, 213, 115, 0.12) !important;
    padding: 4px 10px !important;
    border-radius: 6px !important;
    border: 1px solid rgba(46, 213, 115, 0.25) !important;
    font-size: 0.85rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Cyber-Security Terminal Console Box */
.terminal-console {
    font-family: 'Fira Code', monospace !important;
    background-color: #050811 !important;
    border: 1px solid rgba(46, 213, 115, 0.2) !important;
    border-radius: 8px !important;
    padding: 16px !important;
    color: #2ed573 !important;
    box-shadow: inset 0 0 15px rgba(46, 213, 115, 0.05), 0 5px 15px rgba(0, 0, 0, 0.4) !important;
    line-height: 1.5 !important;
    font-size: 0.9rem !important;
    overflow-y: auto !important;
    max-height: 350px !important;
}

.terminal-line {
    margin-bottom: 6px;
    border-left: 2px solid transparent;
    padding-left: 8px;
}

.terminal-line.incoming {
    border-left-color: #ff4d4d;
    color: #fca5a5 !important;
}

.terminal-line.outgoing {
    border-left-color: #2ed573;
    color: #a7f3d0 !important;
}

.terminal-header {
    background-color: rgba(46, 213, 115, 0.08) !important;
    border-bottom: 1px solid rgba(46, 213, 115, 0.15) !important;
    padding: 8px 12px !important;
    font-size: 0.8rem !important;
    font-weight: bold;
    color: #2ed573 !important;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-radius: 8px 8px 0 0;
}

/* Glowing Pulsate Node Indicator */
.pulsate-node {
    width: 10px;
    height: 10px;
    background-color: #2ed573;
    border-radius: 50%;
    display: inline-block;
    box-shadow: 0 0 10px #2ed573;
    animation: pulsateGreen 1.8s infinite ease-in-out;
    margin-right: 8px;
    vertical-align: middle;
}

@keyframes pulsateGreen {
    0% { transform: scale(0.9); box-shadow: 0 0 8px rgba(46, 213, 115, 0.5); }
    50% { transform: scale(1.15); box-shadow: 0 0 16px rgba(46, 213, 115, 0.8); }
    100% { transform: scale(0.9); box-shadow: 0 0 8px rgba(46, 213, 115, 0.5); }
}

/* Presidio Highlight Badges */
.pii-badge {
    background: rgba(212, 175, 55, 0.12) !important;
    border: 1px solid rgba(212, 175, 55, 0.5) !important;
    border-radius: 4px !important;
    padding: 1px 6px !important;
    font-size: 0.85em !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    display: inline-block !important;
    margin: 2px !important;
    box-shadow: 0 2px 6px rgba(212, 175, 55, 0.15);
    text-shadow: 0 1px 2px rgba(0,0,0,0.5);
    cursor: help;
}

/* Crypto Token Badges in the Vault */
.token-badge {
    background: rgba(99, 102, 241, 0.15) !important;
    border: 1px solid rgba(99, 102, 241, 0.6) !important;
    color: #a5b4fc !important;
    border-radius: 4px !important;
    padding: 2px 6px !important;
    font-family: 'Fira Code', monospace !important;
    font-size: 0.85em !important;
    font-weight: bold !important;
    display: inline-block !important;
    box-shadow: 0 0 8px rgba(99, 102, 241, 0.1);
}

/* Buttons Design Upgrade */
div.stButton > button {
    background: linear-gradient(135deg, #c5a028 0%, #d4af37 100%) !important;
    color: #070a16 !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 12px 24px !important;
    box-shadow: 0 4px 20px rgba(212, 175, 55, 0.25) !important;
    transition: all 0.3s ease !important;
    text-transform: uppercase !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.8px !important;
}

div.stButton > button:hover {
    background: linear-gradient(135deg, #d4af37 0%, #ebd068 100%) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(212, 175, 55, 0.45) !important;
    color: #050811 !important;
}

div.stButton > button:active {
    transform: translateY(1px) !important;
}

/* Streamlit Code & Dataframes override */
div[data-testid="stTable"] table {
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
}

div[data-testid="stDataFrame"] {
    background: rgba(13, 19, 36, 0.5) !important;
    border-radius: 12px !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
}
</style>
"""

# HTML Layout for Hackathon Side Panel Logo
LOGO_HTML = """
<div style="display: flex; align-items: center; margin-bottom: 25px;">
    <div style="background: linear-gradient(135deg, #d4af37 0%, #8a6d1c 100%); width: 45px; height: 45px; border-radius: 10px; display: flex; align-items: center; justify-content: center; margin-right: 15px; box-shadow: 0 0 20px rgba(212, 175, 55, 0.35);">
        <span style="color: #0f172a; font-size: 24px; font-weight: 800;">🛡️</span>
    </div>
    <div>
        <h1 style="margin: 0; padding: 0; font-size: 24px; font-weight: 800; font-family: 'Outfit', sans-serif; background: linear-gradient(135deg, #ffffff 40%, #d4af37 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; letter-spacing: 0.5px;">BOI SHIELD</h1>
        <p style="margin: 0; padding: 0; font-size: 9px; color: #d4af37; font-family: 'Plus Jakarta Sans', sans-serif; letter-spacing: 2px; font-weight: 800; text-transform: uppercase;">Cyber Sec Gatekeeper</p>
    </div>
</div>
"""

def card_container_start():
    return '<div class="card">'

def card_container_end():
    return '</div>'
