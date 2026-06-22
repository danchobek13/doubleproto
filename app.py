import datetime
import pandas as pd
import streamlit as st
from double_site_report import build_payload, render_markdown

st.set_page_config(page_title="Double · Site Intelligence",
                   page_icon="🏗️", layout="centered")

st.title("🏗️ Double")
st.caption("Pre-construction site intelligence для ИЖС в Казахстане. "
           "Введи координаты участка — получи отчёт по грунту, "
           "климату и фундаменту.")

PRESETS = {
    "Астана": (51.1605, 71.4704),
    "Алматы": (43.2389, 76.8897),
    "Актау": (43.6500, 51.2000),
    "Шымкент": (42.3417, 69.5901),
}

if "lat" not in st.session_state:
    st.session_state.lat = 51.1605
if "lon" not in st.session_state:
    st.session_state.lon = 71.4704

st.write("Быстрый выбор города:")
cols = st.columns(len(PRESETS))
for i, (name, (plat, plon)) in enumerate(PRESETS.items()):
    if cols[i].button(name):
        st.session_state.lat = plat
        st.session_state.lon = plon

c1, c2 = st.columns(2)
with c1:
    lat = st.number_input("Широта (lat)", key="lat", format="%.4f")
with c2:
    lon = st.number_input("Долгота (lon)", key="lon", format="%.4f")

st.map(pd.DataFrame({"lat": [lat], "lon": [lon]}), zoom=9)

if st.button("🔍 Построить отчёт", type="primary"):
    with st.spinner("Анализирую участок (климат, грунт, промерзание)…"):
        payload = build_payload(lat, lon)
    st.markdown(render_markdown(payload))
    st.download_button(
        "⬇️ Скачать отчёт (.md)",
        data=render_markdown(payload),
        file_name=f"double_site_{datetime.datetime.now():%Y%m%d_%H%M%S}.md",
        mime="text/markdown",
    )
    if payload.get("data_errors"):
        st.warning("Замечания по данным: " + "; ".join(payload["data_errors"]))

st.divider()
st.caption("MVP. Расчёты предварительные — финальные параметры фундамента после инженерно-геологических изысканий.")
