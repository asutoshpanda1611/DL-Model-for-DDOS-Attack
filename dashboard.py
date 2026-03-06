import streamlit as st
import requests
import pandas as pd
import time
import numpy as np

st.set_page_config(page_title="5G DDoS Monitor", layout="wide")
st.title("📡 Real-Time 5G DDoS Detection System")

API_URL = "http://127.0.0.1:8000/predict"

df = pd.read_csv(r"C:\Users\Asutosh\BEProject\amari_ue_data.csv")

features_38 = [
'ul_retx','dl_retx','ul_tx','dl_tx','ul_bitrate','dl_bitrate',
'ul_mcs','dl_mcs','ul_path_loss','cell_id','tac','epre',
'turbo_decoder_avg','initial_ta',
'bearer_0_pdu_session_id','bearer_0_dl_total_bytes',
'bearer_0_qos_flow_id','bearer_0_sst','bearer_0_ul_total_bytes',
'bearer_1_pdu_session_id','bearer_1_dl_total_bytes',
'bearer_1_qos_flow_id','bearer_1_sst','bearer_1_ul_total_bytes',
't3512','ue_aggregate_max_bitrate_dl','ue_aggregate_max_bitrate_ul',
'ul_err','ul_n_layer','ul_phr','ul_rank',
'dl_err','cqi','p_ue','pusch_snr','ri',
'turbo_decoder_max','turbo_decoder_min'
]

if "history" not in st.session_state:
    st.session_state.history = []

if "logs" not in st.session_state:
    st.session_state.logs = []

prob_placeholder = st.empty()
status_placeholder = st.empty()
chart_placeholder = st.empty()

st.subheader("Detection Logs")
log_table = st.empty()

for idx, row in df.iterrows():

    payload = {}

    for f in features_38:
        value = float(row[f])

        if np.isnan(value) or np.isinf(value):
            value = 0.0

        payload[f] = value

    try:
        response = requests.post(API_URL, json=payload)
        result = response.json()

        prob = result["attack_probability"]
        malicious = result["malicious"]

        st.session_state.history.append(prob)

        prob_placeholder.metric("🚨 Attack Probability", f"{prob:.3f}")

        if malicious:
            status = "Attack"
            status_placeholder.error("🚨 MALICIOUS TRAFFIC DETECTED")
        else:
            status = "Normal"
            status_placeholder.success("✅ Benign Traffic")

        chart_placeholder.line_chart(st.session_state.history)

        log_entry = {
            "Time": time.strftime("%H:%M:%S"),
            "Packet": idx,
            "Attack Probability": round(prob,3),
            "Status": status
        }

        st.session_state.logs.append(log_entry)

        log_df = pd.DataFrame(st.session_state.logs)

        log_table.dataframe(log_df, use_container_width=True)

        time.sleep(1)

    except Exception as e:
        status_placeholder.error(f"API Error: {e}")
        break