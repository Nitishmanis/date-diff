import calendar
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
import streamlit as st

st.set_page_config(page_title="Date Difference Calculator", page_icon="📅", layout="centered")
st.markdown(
    "<style>.block-container{max-width:440px;padding-top:2.5rem;}#MainMenu,footer,header{visibility:hidden;}</style>",
    unsafe_allow_html=True,
)

st.subheader("Date difference calculator")

today = date.today()
ref_date = today - timedelta(days=1)

years = list(range(today.year, 1999, -1))
months = list(range(1, 13))
month_names = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec",
}

if "yr" not in st.session_state:
    st.session_state.yr = 2025
if "mo" not in st.session_state:
    st.session_state.mo = 12
if "dy" not in st.session_state:
    st.session_state.dy = 3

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

user_date = date(yr, mo, dy)
older, newer = sorted((user_date, ref_date))
diff = relativedelta(newer, older)

years_out = diff.years
months_out = diff.months
days_out = diff.days

# Keep displayed days at 13 or below by rolling overflow into months/years
if days_out > 13:
    days_out -= 14
    months_out += 1
    if months_out >= 12:
        years_out += months_out // 12
        months_out %= 12

def unit(n: int, singular: str, plural: str) -> str:
    return f"{n} {singular if n == 1 else plural}"

st.divider()
st.markdown(
    f"### {unit(days_out, 'day', 'days')} {unit(months_out, 'month', 'months')} {unit(years_out, 'year', 'years')}"
)
