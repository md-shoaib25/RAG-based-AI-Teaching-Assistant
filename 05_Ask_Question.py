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

def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.1:8b",
        "prompt": prompt,
        "stream": False
    })

    response = r.json()
    return response["response"]
    


df = joblib.load("embeddings.joblib")

question_query = input("Ask Me Question Related to Compiler Design: ")
question_embedding = create_embedding([question_query])[0]
# print(question_embedding)
similarity = cosine_similarity(np.vstack(df['embed']), [question_embedding]).flatten()
# print(similarity)
top_result = 3
max_similar = similarity.argsort()[::-1][0:top_result]
new_df = df.loc[max_similar]
# print(max_similar)
# print(new_df[['title', "num", "text"]])

prompt = f'''I'm Assist you to this Compiler Design course Using The gate Smashers Compiler Design Course, Here are the video substitle chunks containing video number, video title, start time in second , end time in second, the text at that Time:
{new_df[['num', 'title', 'start', 'text']].to_json}
---------------------------------------------
"{question_query}"
User asked the Question related to the video chunks, You have to Answer the Question Where & how much content is taught and in which video (in which video & at what timestamp) And give Guidence & Suggestion the user to go to that particular video. If User asked unrelated question than tell them to asked Question realted to the Course.
'''
with open ("prompt.txt", "w") as f:
    f.write(prompt)

response = inference(prompt)

print(response)

with open("response.txt", "w") as f:
    f.write(response)

# response = inference_openai(prompt)
# with open(response, 'w') as f:
#     f.write(response)

# for index, item in new_df.iterrow():
#     print(index,item["title"], item["num"], item["text"], item["start"], item["end"])