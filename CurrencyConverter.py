import streamlit as st
import requests
import pandas as pd
from datetime import datetime

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Currency Converter",
    page_icon="💱",
    layout="centered"
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
  /* Import Google Font */
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

  /* --- Global Reset & Gradient Background --- */
  html, body, [data-testid="stAppViewContainer"] {
    font-family: 'Inter', sans-serif;
  }

  [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
  }

  [data-testid="stHeader"] {
    background: transparent;
  }

  /* --- Glassmorphism Card --- */
  .glass-card {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.18);
    border-radius: 20px;
    padding: 2rem;
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.37);
    margin-bottom: 1.5rem;
  }

  /* --- Title --- */
  .app-title {
    text-align: center;
    font-size: 2.2rem;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.5px;
    margin-bottom: 0.25rem;
  }

  .app-subtitle {
    text-align: center;
    font-size: 0.95rem;
    color: rgba(255,255,255,0.55);
    margin-bottom: 2rem;
  }

  /* --- Currency Labels --- */
  .currency-label {
    font-size: 0.8rem;
    font-weight: 600;
    color: rgba(255,255,255,0.6);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.3rem;
  }

  /* --- Result Box --- */
  .result-box {
    background: linear-gradient(135deg, rgba(99,102,241,0.35), rgba(168,85,247,0.35));
    border: 1px solid rgba(168,85,247,0.5);
    border-radius: 14px;
    padding: 1.5rem;
    text-align: center;
    margin: 1rem 0;
  }

  .result-amount {
    font-size: 2.4rem;
    font-weight: 700;
    color: #e0e7ff;
  }

  .result-rate {
    font-size: 0.85rem;
    color: rgba(255,255,255,0.55);
    margin-top: 0.4rem;
  }

  /* --- Swap Button --- */
  .stButton > button {
    width: 100%;
    border-radius: 12px;
    font-weight: 600;
    font-size: 1rem;
    border: none;
    transition: all 0.2s ease;
  }

  /* --- History Table --- */
  .history-row {
    background: rgba(255,255,255,0.06);
    border-radius: 10px;
    padding: 0.65rem 1rem;
    margin-bottom: 0.5rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.88rem;
    color: rgba(255,255,255,0.85);
    border: 1px solid rgba(255,255,255,0.08);
  }

  .history-time {
    font-size: 0.75rem;
    color: rgba(255,255,255,0.4);
  }

  /* --- Streamlit overrides for dark glass theme --- */
  label, .stSelectbox label, .stNumberInput label {
    color: rgba(255,255,255,0.7) !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
  }

  [data-testid="stNumberInput"] input,
  [data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.10) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-size: 1rem !important;
  }

  /* Error / success */
  [data-testid="stAlert"] {
    border-radius: 12px;
  }

  /* Spinner colour tweak */
  .stSpinner > div {
    border-top-color: #818cf8 !important;
  }

  /* Section divider */
  hr {
    border-color: rgba(255,255,255,0.1);
    margin: 1.5rem 0;
  }
</style>
""", unsafe_allow_html=True)

# ─── Currency Data (flag emoji + name) ──────────────────────────────────────
CURRENCIES = {
    "INR": ("🇮🇳", "Indian Rupee"),
    "USD": ("🇺🇸", "US Dollar"),
    "EUR": ("🇪🇺", "Euro"),
    "GBP": ("🇬🇧", "British Pound"),
    "JPY": ("🇯🇵", "Japanese Yen"),
    "AUD": ("🇦🇺", "Australian Dollar"),
    "RUB": ("🇷🇺", "Russian Ruble"),
    "PKR": ("🇵🇰", "Pakistani Rupee"),
    "CAD": ("🇨🇦", "Canadian Dollar"),
    "CHF": ("🇨🇭", "Swiss Franc"),
    "CNY": ("🇨🇳", "Chinese Yuan"),
    "SGD": ("🇸🇬", "Singapore Dollar"),
    "AED": ("🇦🇪", "UAE Dirham"),
    "SAR": ("🇸🇦", "Saudi Riyal"),
    "MYR": ("🇲🇾", "Malaysian Ringgit"),
    "THB": ("🇹🇭", "Thai Baht"),
    "ZAR": ("🇿🇦", "South African Rand"),
    "BRL": ("🇧🇷", "Brazilian Real"),
    "KRW": ("🇰🇷", "South Korean Won"),
    "NZD": ("🇳🇿", "New Zealand Dollar"),
}

def fmt_currency(code):
    flag, name = CURRENCIES[code]
    return f"{flag}  {code} — {name}"

# ─── Session State Defaults ──────────────────────────────────────────────────
if "from_currency" not in st.session_state:
    st.session_state.from_currency = "INR"
if "to_currency" not in st.session_state:
    st.session_state.to_currency = "USD"
if "history" not in st.session_state:
    st.session_state.history = []

# ─── Swap Callback ───────────────────────────────────────────────────────────
def swap_currencies():
    st.session_state.from_currency, st.session_state.to_currency = (
        st.session_state.to_currency,
        st.session_state.from_currency,
    )

# ─── API Fetch ───────────────────────────────────────────────────────────────
@st.cache_data(ttl=300)   # cache rates for 5 minutes
def fetch_rates(base: str):
    url = f"https://api.exchangerate-api.com/v4/latest/{base}"
    r = requests.get(url, timeout=8)
    r.raise_for_status()
    return r.json()["rates"]

# ─── UI ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="app-title">💱 Currency Converter</div>', unsafe_allow_html=True)
st.markdown('<div class="app-subtitle">Live exchange rates · Updated every 5 min</div>', unsafe_allow_html=True)

# ── Main glass card ──────────────────────────────────────────────────────────
with st.container():
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)

    # Amount input with validation
    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=1.0,
        format="%.2f",
        help="Enter a positive number to convert",
    )

    col1, col_swap, col2 = st.columns([5, 1, 5])

    currency_options = list(CURRENCIES.keys())
    from_labels = [fmt_currency(c) for c in currency_options]
    to_labels   = [fmt_currency(c) for c in currency_options]

    with col1:
        from_idx = currency_options.index(st.session_state.from_currency)
        from_sel = st.selectbox("From", from_labels, index=from_idx, key="from_sel")
        st.session_state.from_currency = currency_options[from_labels.index(from_sel)]

    with col_swap:
        st.markdown("<div style='margin-top:1.7rem;text-align:center;'>", unsafe_allow_html=True)
        st.button("⇄", on_click=swap_currencies, help="Swap currencies")
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        to_idx = currency_options.index(st.session_state.to_currency)
        to_sel = st.selectbox("To", to_labels, index=to_idx, key="to_sel")
        st.session_state.to_currency = currency_options[to_labels.index(to_sel)]

    st.markdown("</div>", unsafe_allow_html=True)   # close glass-card

# ── Convert button ────────────────────────────────────────────────────────────
convert_clicked = st.button("Convert →", type="primary", use_container_width=True)

if convert_clicked:
    # ── Input Validation ────────────────────────────────────────────────────
    if amount <= 0:
        st.error("⚠️  Please enter an amount greater than 0.")
    elif st.session_state.from_currency == st.session_state.to_currency:
        st.warning("The source and target currencies are the same — no conversion needed.")
    else:
        from_code = st.session_state.from_currency
        to_code   = st.session_state.to_currency

        with st.spinner("Fetching live rates…"):
            try:
                rates = fetch_rates(from_code)
                rate      = rates[to_code]
                converted = amount * rate

                # ── Result display ──────────────────────────────────────────
                flag_from = CURRENCIES[from_code][0]
                flag_to   = CURRENCIES[to_code][0]

                st.markdown(f"""
                <div class="result-box">
                    <div class="result-amount">
                        {flag_to} {converted:,.4f} {to_code}
                    </div>
                    <div class="result-rate">
                        {flag_from} {amount:,.2f} {from_code}
                        &nbsp;=&nbsp;
                        1 {from_code} = {rate:.4f} {to_code}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                # ── Save to history ─────────────────────────────────────────
                st.session_state.history.insert(0, {
                    "time":      datetime.now().strftime("%H:%M:%S"),
                    "from":      f"{flag_from} {amount:,.2f} {from_code}",
                    "to":        f"{flag_to} {converted:,.4f} {to_code}",
                    "rate":      f"1 {from_code} = {rate:.4f} {to_code}",
                })
                # Keep last 10 entries
                st.session_state.history = st.session_state.history[:10]

            except requests.exceptions.ConnectionError:
                st.error("🌐  No internet connection. Please check your network and try again.")
            except requests.exceptions.Timeout:
                st.error("⏱️  The request timed out. Please try again.")
            except Exception as e:
                st.error(f"❌  Failed to fetch rates: {e}")

# ── Conversion History ────────────────────────────────────────────────────────
if st.session_state.history:
    st.markdown("---")
    col_h, col_clear = st.columns([4, 1])
    with col_h:
        st.markdown("#### 🕘 Conversion History")
    with col_clear:
        if st.button("Clear", use_container_width=True):
            st.session_state.history = []
            st.rerun()

    for entry in st.session_state.history:
        st.markdown(f"""
        <div class="history-row">
            <span>{entry['from']} → {entry['to']}</span>
            <span class="history-time">⏱ {entry['time']} &nbsp;|&nbsp; {entry['rate']}</span>
        </div>
        """, unsafe_allow_html=True)