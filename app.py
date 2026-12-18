import calendar
from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st

st.set_page_config(page_title="Date Difference Calculator", page_icon="📅", layout="centered")
st.markdown(
    "<style>.block-container{max-width:440px;padding-top:2.5rem;}#MainMenu,footer,header{visibility:hidden;}</style>",
    unsafe_allow_html=True,
)

st.subheader("Date difference calculator")

ist = ZoneInfo("Asia/Kolkata")
today = datetime.now(ist).date()
ref_date = today # Matches 18.12.26 in your note; change to today - timedelta(days=1) for yesterday

years = list(range(today.year, 1999, -1))
months = list(range(1, 13))
month_names = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec",
}

if "yr" not in st.session_state:
    st.session_state.yr = 2024
if "mo" not in st.session_state:
    st.session_state.mo = 1
if "dy" not in st.session_state:
    st.session_state.dy = 24

if st.session_state.yr == today.year and st.session_state.mo > today.month:
    st.session_state.mo = today.month

max_day = (
    today.day
    if (st.session_state.yr == today.year and st.session_state.mo == today.month)
    else calendar.monthrange(st.session_state.yr, st.session_state.mo)[1]
)
if st.session_state.dy > max_day:
    st.session_state.dy = max_day

c_y, c_m, c_d = st.columns([1.15, 1.3, 1])
with c_y:
    yr = st.selectbox("Year", years, key="yr", label_visibility="collapsed")
with c_m:
    mo = st.selectbox(
        "Month",
        months,
        key="mo",
        format_func=lambda m: f"{m:02d} {month_names[m]}",
        label_visibility="collapsed",
    )

valid_max_day = (
    today.day
    if (yr == today.year and mo == today.month)
    else calendar.monthrange(yr, mo)[1]
)
days = list(range(1, valid_max_day + 1))
if st.session_state.dy > valid_max_day:
    st.session_state.dy = valid_max_day

with c_d:
    dy = st.selectbox(
        "Day",
        days,
        key="dy",
        format_func=lambda d: f"{d:02d}",
        label_visibility="collapsed",
    )

# Column-wise subtraction with 30-day month borrow and 12-month year borrow
y1, m1, d1 = ref_date.year, ref_date.month, ref_date.day
y2, m2, d2 = yr, mo, dy

if (y2, m2, d2) > (y1, m1, d1):
    y1, m1, d1, y2, m2, d2 = y2, m2, d2, y1, m1, d1

if d1 < d2:
    d1 += 30
    m1 -= 1
if m1 < m2:
    m1 += 12
    y1 -= 1

days_out = d1 - d2
months_out = m1 - m2
years_out = y1 - y2

def unit(n: int, singular: str, plural: str) -> str:
    return f"{n} {singular if n == 1 else plural}"

formatted = (
    f"{unit(days_out, 'Day', 'Days')} &nbsp;&nbsp;&nbsp;&nbsp; "
    f"{unit(months_out, 'Month', 'Months')} &nbsp;&nbsp;&nbsp;&nbsp; "
    f"{unit(years_out, 'Year', 'Years')}"
)

st.divider()
st.markdown(f"### {formatted}", unsafe_allow_html=True)
