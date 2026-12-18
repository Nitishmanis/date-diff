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


On Fri, 18 Dec 2026, 14:57 Nitish Mani Senthil, <snitishmanisenthil@gmail.com> wrote:
streamlit
python-dateutil


import calendar
from datetime import date, datetime, timedelta
from dateutil.relativedelta import relativedelta
import streamlit as st

st.set_page_config(page_title="Date Diff", page_icon="📅", layout="centered")
st.markdown(
    "<style>.block-container{max-width:440px;padding-top:2.5rem;}#MainMenu,footer,header{visibility:hidden;}</style>",
    unsafe_allow_html=True,
)

today = date.today()
ref_date = today - timedelta(days=1) # Yesterday (17.12.2026)
min_date = date(2000, 1, 1)

years = list(range(today.year, 1999, -1)) # 2026 down to 2000
months = list(range(1, 13))
month_names = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec",
}

if "selected_date" not in st.session_state:
    st.session_state.selected_date = date(2025, 12, 3)

if "text_date" not in st.session_state:
    st.session_state.text_date = st.session_state.selected_date.strftime("%d.%m.%Y")


def set_date(d: date):
    d = max(min_date, min(d, today))
    st.session_state.selected_date = d
    st.session_state.text_date = d.strftime("%d.%m.%Y")


def parse_manual_date(raw: str) -> date | None:
    cleaned = raw.strip().replace("/", ".").replace("-", ".").replace(" ", ".")
    for fmt in ("%d.%m.%Y", "%d.%m.%y", "%Y.%m.%d"):
        try:
            parsed = datetime.strptime(cleaned, fmt).date()
            if min_date <= parsed <= today:
                return parsed
        except ValueError:
            continue
    return None


def on_text_change():
    parsed = parse_manual_date(st.session_state.text_date)
    if parsed:
        st.session_state.selected_date = parsed
        st.session_state.text_date = parsed.strftime("%d.%m.%Y")
        st.session_state.input_error = ""
    else:
        st.session_state.input_error = "Use DD.MM.YYYY or D.M.YY (2000 to today)"


# 1. Manual typing + Calendar popover side-by-side
t_col, cal_col = st.columns([4, 0.85])
with t_col:
    st.text_input(
        "Type date",
        key="text_date",
        placeholder="e.g. 3.12.25 or 03.12.2025",
        on_change=on_text_change,
        label_visibility="collapsed",
    )

with cal_col:
    with st.popover("📅"):
        picked = st.date_input(
            "Calendar",
            value=st.session_state.selected_date,
            min_value=min_date,
            max_value=today,
            format="DD.MM.YYYY",
            label_visibility="collapsed",
        )
        if picked != st.session_state.selected_date:
            set_date(picked)
            st.rerun()

if st.session_state.get("input_error"):
    st.caption(f":red[{st.session_state.input_error}]")

# 2. Quick Year / Month / Day dropdowns synced with the same date
cur = st.session_state.selected_date
c_y, c_m, c_d = st.columns([1.2, 1.3, 1])

with c_y:
    yr = st.selectbox("Year", years, index=years.index(cur.year), label_visibility="collapsed")
with c_m:
    mo = st.selectbox(
        "Month",
        months,
        index=cur.month - 1,
        format_func=lambda m: f"{m:02d} {month_names[m]}",
        label_visibility="collapsed",
    )

max_day = today.day if (yr == today.year and mo == today.month) else calendar.monthrange(yr, mo)[1]
days = list(range(1, max_day + 1))
with c_d:
    dy = st.selectbox("Day", days, index=min(cur.day - 1, len(days) - 1), format_func=lambda d: f"{d:02d}", label_visibility="collapsed")

synced = min(date(yr, mo, min(dy, calendar.monthrange(yr, mo)[1])), today)
if synced != cur:
    set_date(synced)
    st.rerun()

# 3. Output
user_date = st.session_state.selected_date
older, newer = sorted((user_date, ref_date))
diff = relativedelta(newer, older)

st.divider()
st.caption(f"{user_date.strftime('%d.%m.%Y')} vs {ref_date.strftime('%d.%m.%Y')} (yesterday)")

m1, m2, m3 = st.columns(3)
m1.metric("Date", diff.days)
m2.metric("Month", diff.months)
m3.metric("Year", diff.years)
