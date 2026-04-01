"""UHH WHAT?! - A Streamlit translator app converted from PyQt5."""

import streamlit as st
from deep_translator import GoogleTranslator

# ── Language data ─────────────────────────────────────────────────────────────
LANGUAGES = {
    'af': 'afrikaans', 'sq': 'albanian', 'am': 'amharic', 'ar': 'arabic',
    'hy': 'armenian', 'az': 'azerbaijani', 'eu': 'basque', 'be': 'belarusian',
    'bn': 'bengali', 'bs': 'bosnian', 'bg': 'bulgarian', 'ca': 'catalan',
    'ceb': 'cebuano', 'ny': 'chichewa', 'zh-cn': 'chinese (simplified)',
    'zh-tw': 'chinese (traditional)', 'co': 'corsican', 'hr': 'croatian',
    'cs': 'czech', 'da': 'danish', 'nl': 'dutch', 'en': 'english',
    'eo': 'esperanto', 'et': 'estonian', 'tl': 'filipino', 'fi': 'finnish',
    'fr': 'french', 'fy': 'frisian', 'gl': 'galician', 'ka': 'georgian',
    'de': 'german', 'el': 'greek', 'gu': 'gujarati', 'ht': 'haitian creole',
    'ha': 'hausa', 'haw': 'hawaiian', 'he': 'hebrew', 'hi': 'hindi',
    'hmn': 'hmong', 'hu': 'hungarian', 'is': 'icelandic', 'ig': 'igbo',
    'id': 'indonesian', 'ga': 'irish', 'it': 'italian', 'ja': 'japanese',
    'jw': 'javanese', 'kn': 'kannada', 'kk': 'kazakh', 'km': 'khmer',
    'ko': 'korean', 'ku': 'kurdish (kurmanji)', 'ky': 'kyrgyz', 'lo': 'lao',
    'la': 'latin', 'lv': 'latvian', 'lt': 'lithuanian', 'lb': 'luxembourgish',
    'mk': 'macedonian', 'mg': 'malagasy', 'ms': 'malay', 'ml': 'malayalam',
    'mt': 'maltese', 'mi': 'maori', 'mr': 'marathi', 'mn': 'mongolian',
    'my': 'myanmar (burmese)', 'ne': 'nepali', 'no': 'norwegian', 'or': 'odia',
    'ps': 'pashto', 'fa': 'persian', 'pl': 'polish', 'pt': 'portuguese',
    'pa': 'punjabi', 'ro': 'romanian', 'ru': 'russian', 'sm': 'samoan',
    'gd': 'scots gaelic', 'sr': 'serbian', 'st': 'sesotho', 'sn': 'shona',
    'sd': 'sindhi', 'si': 'sinhala', 'sk': 'slovak', 'sl': 'slovenian',
    'so': 'somali', 'es': 'spanish', 'su': 'sundanese', 'sw': 'swahili',
    'sv': 'swedish', 'tg': 'tajik', 'ta': 'tamil', 'te': 'telugu',
    'th': 'thai', 'tr': 'turkish', 'uk': 'ukrainian', 'ur': 'urdu',
    'ug': 'uyghur', 'uz': 'uzbek', 'vi': 'vietnamese', 'cy': 'welsh',
    'xh': 'xhosa', 'yi': 'yiddish', 'yo': 'yoruba', 'zu': 'zulu',
}

values = [lang.title() for lang in LANGUAGES.values()]
value_to_key = {v.lower(): k for k, v in LANGUAGES.items()}

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(page_title="UHH WHAT?!", page_icon="🌐", layout="wide")

# ── Custom CSS (original colors) ──────────────────────────────────────────────
st.markdown("""
<style>
html, body, [class*="css"] {
    font-family: 'Segoe UI', Arial, sans-serif;
    background-color: #2b2b2b;
    color: #ffffff;
    font-weight: bold;
}

.stApp { background-color: #2b2b2b; }

h1 {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 2.2rem !important;
    font-weight: bold;
    color: #ffffff;
    margin-bottom: 0 !important;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stTextArea"] label {
    font-size: 14px;
    font-weight: bold;
    color: #ffffff !important;
}

div[data-testid="stSelectbox"] > div > div {
    background-color: #1e1e1e !important;
    border: 2px solid #444 !important;
    border-radius: 4px !important;
    color: #ffffff !important;
    font-size: 14px !important;
    font-weight: bold !important;
}

textarea {
    background-color: #1e1e1e !important;
    border: 2px solid #444 !important;
    border-radius: 4px !important;
    color: #ffffff !important;
    font-family: 'Segoe UI', Arial, sans-serif !important;
    font-size: 15px !important;
    font-weight: bold !important;
}

textarea:focus { border-color: #1565c0 !important; }

.stButton > button {
    background-color: #0d47a1;
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 16px 28px;
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 16px;
    font-weight: bold;
    width: 100%;
    cursor: pointer;
    transition: background-color 0.2s ease, transform 0.15s ease, box-shadow 0.2s ease;
    box-shadow: 0 2px 6px rgba(0,0,0,0.4);
}

.stButton > button:hover {
    background-color: #1565c0 !important;
    color: #ffffff !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(21, 101, 192, 0.55) !important;
}
.stButton > button:active {
    background-color: #0a3a7d !important;
    transform: translateY(0px);
    box-shadow: 0 2px 6px rgba(0,0,0,0.4) !important;
}

.output-box {
    background-color: #1e1e1e;
    border: 2px solid #444;
    border-radius: 4px;
    padding: 0.75rem;
    min-height: 200px;
    font-size: 15px;
    font-weight: bold;
    color: #ffffff;
    font-family: 'Segoe UI', Arial, sans-serif;
    white-space: pre-wrap;
    word-wrap: break-word;
}

.output-label {
    font-size: 14px;
    font-weight: bold;
    color: #ffffff;
    margin-bottom: 0.4rem;
}

.divider {
    border: none;
    border-top: 1px solid #444;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "output_text" not in st.session_state:
    st.session_state.output_text = ""
if "input_text" not in st.session_state:
    st.session_state.input_text = ""
if "src_lang" not in st.session_state:
    st.session_state.src_lang = "English"
if "dest_lang" not in st.session_state:
    st.session_state.dest_lang = "Spanish"

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("<h1>UHH WHAT?!</h1>", unsafe_allow_html=True)
st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ── Language selectors ────────────────────────────────────────────────────────
col1, mid, col2 = st.columns([5, 1, 5])

with col1:
    src_lang = st.selectbox(
        "From",
        values,
        index=values.index(st.session_state.src_lang),
        key="src_select"
    )

with mid:
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.button("⇄", help="Switch languages"):
        st.session_state.src_lang = st.session_state.dest_lang
        st.session_state.dest_lang = src_lang
        old_input = st.session_state.input_text
        st.session_state.input_text = st.session_state.output_text
        st.session_state.output_text = old_input
        st.rerun()

with col2:
    dest_lang = st.selectbox(
        "To",
        values,
        index=values.index(st.session_state.dest_lang),
        key="dest_select"
    )

st.session_state.src_lang = src_lang
st.session_state.dest_lang = dest_lang

# ── Text areas ────────────────────────────────────────────────────────────────
col_in, col_out = st.columns(2)

with col_in:
    input_text = st.text_area(
        "Input Text",
        value=st.session_state.input_text,
        height=220,
        placeholder="Type something to translate...",
        key="input_area"
    )
    st.session_state.input_text = input_text

with col_out:
    st.markdown('<p class="output-label">Translation</p>',
                unsafe_allow_html=True)
    st.markdown(
        f'<div class="output-box">{st.session_state.output_text or "<span style=\'color:#666\'>Translation will appear here...</span>"}</div>',
        unsafe_allow_html=True
    )

# ── Buttons ───────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
btn1, btn2, btn3 = st.columns([3, 1, 1])

with btn1:
    if st.button("Translate!", key="translate_btn"):
        if input_text.strip():
            try:
                src_key = value_to_key[src_lang.lower()]
                dest_key = value_to_key[dest_lang.lower()]
                translator = GoogleTranslator(source=src_key, target=dest_key)
                st.session_state.output_text = translator.translate(input_text)
                st.rerun()
            except ValueError as e:
                st.error(f"Invalid language selection: {e}")
            except ConnectionError as e:
                st.error(
                    f"Network error: Unable to connect to translation service. {e}")
            except TimeoutError as e:
                st.error(f"Translation request timed out: {e}")
        else:
            st.warning("Please enter some text to translate.")

with btn3:
    if st.button("Reset", key="reset_btn"):
        st.session_state.input_text = ""
        st.session_state.output_text = ""
        st.rerun()
