from fastapi import FastAPI
from tensorflow.keras.models import load_model
import joblib
import numpy as np

app = FastAPI()

model = load_model("ddos_model.keras", compile=False)

scaler = joblib.load("scaler.pkl")

features_38 = [
    'ul_retx',
    'dl_retx',
    'ul_tx',
    'dl_tx',
    'ul_bitrate',
    'dl_bitrate',
    'ul_mcs',
    'dl_mcs',
    'ul_path_loss',
    'cell_id',
    'tac',
    'epre',
    'turbo_decoder_avg',
    'initial_ta',
    'bearer_0_pdu_session_id',
    'bearer_0_dl_total_bytes',
    'bearer_0_qos_flow_id',
    'bearer_0_sst',
    'bearer_0_ul_total_bytes',
    'bearer_1_pdu_session_id',
    'bearer_1_dl_total_bytes',
    'bearer_1_qos_flow_id',
    'bearer_1_sst',
    'bearer_1_ul_total_bytes',
    't3512',
    'ue_aggregate_max_bitrate_dl',
    'ue_aggregate_max_bitrate_ul',
    'ul_err',
    'ul_n_layer',
    'ul_phr',
    'ul_rank',
    'dl_err',
    'cqi',
    'p_ue',
    'pusch_snr',
    'ri',
    'turbo_decoder_max',
    'turbo_decoder_min',
]


@app.post("/predict")
def predict(data: dict):

    values = np.array([data[f] for f in features_38]).reshape(1, 1, -1) 

    values_scaled = scaler.transform(values.reshape(1, -1))  

    values_scaled = values_scaled.reshape(1, 1, -1)  

    prob = float(model.predict(values_scaled)[0][0])
    prediction = int(prob >= 0.5)

    return {
        "attack_probability": prob,
        "malicious": prediction
    }