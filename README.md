# Live Currency Converter

A real-time currency converter built with **Python** and **Streamlit**, featuring a glassmorphism UI, live exchange rates, and conversion history.

---

##  Features

- 🌐 **Live exchange rates** — fetches from [ExchangeRate-API](https://www.exchangerate-api.com/) and caches for 5 minutes
- 🔁 **Currency swap** — one-click ⇄ button to flip source and target currencies
- 🏳️ **Country flags & names** — every dropdown option shows a flag emoji, currency code, and full name
- 🔍 **Searchable dropdowns** — type a currency code, name, or country to filter instantly
- ✅ **Input validation** — blocks conversion on zero/negative amounts or identical currencies
- 🕘 **Conversion history** — last 10 conversions shown with timestamps and exchange rates
- 🎨 **Glassmorphism UI** — gradient background, frosted-glass cards, and a styled result box
- ⚡ **Rate caching** — avoids redundant API calls with a 5-minute TTL cache

---

##  Demo

```
💱 Currency Converter
Live exchange rates · Updated every 5 min

Amount: 1000
From:   🇮🇳 INR — Indian Rupee
  ⇄
To:     🇺🇸 USD — US Dollar

[ Convert → ]

🇺🇸 11.9500 USD
1000.00 INR  |  1 INR = 0.0120 USD
```

---

##  Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/currency-converter.git
cd currency-converter
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run currency_converter.py
```

The app opens automatically at `http://localhost:8501`.

---

##  Project Structure

```
currency-converter/
│
├── currency_converter.py   # Main Streamlit application
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

---

##  Requirements

**`requirements.txt`**

```
streamlit>=1.32.0
requests>=2.31.0
pandas>=2.0.0
```

Python **3.8 or higher** is required.

---

##  Supported Currencies

| Flag | Code | Currency |
|------|------|----------|
| 🇮🇳 | INR | Indian Rupee |
| 🇺🇸 | USD | US Dollar |
| 🇪🇺 | EUR | Euro |
| 🇬🇧 | GBP | British Pound |
| 🇯🇵 | JPY | Japanese Yen |
| 🇦🇺 | AUD | Australian Dollar |
| 🇷🇺 | RUB | Russian Ruble |
| 🇵🇰 | PKR | Pakistani Rupee |
| 🇨🇦 | CAD | Canadian Dollar |
| 🇨🇭 | CHF | Swiss Franc |
| 🇨🇳 | CNY | Chinese Yuan |
| 🇸🇬 | SGD | Singapore Dollar |
| 🇦🇪 | AED | UAE Dirham |
| 🇸🇦 | SAR | Saudi Riyal |
| 🇲🇾 | MYR | Malaysian Ringgit |
| 🇹🇭 | THB | Thai Baht |
| 🇿🇦 | ZAR | South African Rand |
| 🇧🇷 | BRL | Brazilian Real |
| 🇰🇷 | KRW | South Korean Won |
| 🇳🇿 | NZD | New Zealand Dollar |

---

##  How It Works

1. The user enters an amount and selects source/target currencies.
2. On clicking **Convert →**, the app fetches live rates from the ExchangeRate-API.
3. Rates are **cached for 5 minutes** using `@st.cache_data` to avoid redundant API calls.
4. The converted result is displayed in a styled result card.
5. Each successful conversion is appended to the **session history**.

```
Amount × Exchange Rate = Converted Amount
e.g.  1000 INR × 0.0120 = 12.00 USD
```

---

##  Customisation

**Add more currencies** — extend the `CURRENCIES` dict in `currency_converter.py`:

```python
CURRENCIES = {
    "INR": ("🇮🇳", "Indian Rupee"),
    "XYZ": ("🏳️", "Your Currency"),   # add here
    ...
}
```

**Change cache duration** — adjust the `ttl` (seconds) on the fetch function:

```python
@st.cache_data(ttl=600)   # cache for 10 minutes
def fetch_rates(base: str):
    ...
```

**Change history limit** — update the slice in the history section:

```python
st.session_state.history = st.session_state.history[:20]  # keep last 20
```

---

##  API Reference

This app uses the free tier of [ExchangeRate-API](https://www.exchangerate-api.com/).

- **Endpoint:** `https://api.exchangerate-api.com/v4/latest/{BASE_CURRENCY}`
- **Rate limit:** 1,500 requests/month on the free plan
- **No API key required** for the v4 free endpoint

---

## 🤝 Contributing

Pull requests are welcome! To contribute:

1. Fork the repository
2. Create a feature branch — `git checkout -b feature/my-feature`
3. Commit your changes — `git commit -m "Add my feature"`
4. Push to the branch — `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it.
