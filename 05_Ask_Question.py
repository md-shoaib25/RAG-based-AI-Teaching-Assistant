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

df = joblib.load("embeddings.joblib")

question_query = input("Ask Me Question Related to Compiler Design: ")
question_embedding = create_embedding([question_query])[0]
# print(question_embedding)
similarity = cosine_similarity(np.vstack(df['embed']), [question_embedding]).flatten()
# print(similarity)
max_similar = similarity.argsort()[::-1][0:3]
new_df = df.loc[max_similar]
# print(max_similar)
# print(new_df[['title', "num", "text"]])

for index, item in new_df.iterrow():
    print(index,item["title"], item["num"], item["text"], item["start"], item["end"])