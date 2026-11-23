import requests
import numpy as np
import pandas as pd
import joblib
import json
import os
from sklearn.metrics.pairwise import cosine_similarity

def create_embedding(text):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text
    })

    embed = r.json()["embeddings"]
    return embed

jsons = os.listdir("Jsons")
# print(json_list)
my_dicts = []
chunk_id = 0

for json_file in jsons:
    with open(f"Jsons/{json_file}") as f:
        content = json.load(f)
    print(f"Create Embedding for : {json_file}")
    embeddings = create_embedding([c['text'] for c in content['chunks']])

    for i, chunk in enumerate (content['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embed'] = embeddings[i]
        chunk_id += 1
        my_dicts.append(chunk)
        # print(chunk)
        
df = pd.DataFrame.from_records(my_dicts)
# print(df)
joblib.dump(df, "embeddings.joblib")

