import pandas as pd
import requests
import time
import numpy as np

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

while True:
    for _, row in df.iterrows():

	    payload = {}
	    for f in features_38:
	        value = float(row[f])
	        if np.isnan(value) or np.isinf(value):
	            value = 0.0
	        payload[f] = value
	
	    r = requests.post("http://127.0.0.1:8000/predict", json=payload)
	
	    print(r.json())
	
	    time.sleep(1)

