import os
import math
import json

n=8

for filename in os.listdir("Jsons"):
    if filename.endswith(".json"):
        file_path = os.path.join("Jsons", filename)
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            new_chunks = []
            num_chunks = len(data["chunks"])
            num_grp = math.ceil(num_chunks/n)
            for i in range(num_grp):
                strt_idx = i*n
                end_idx = min((1 + i)*n, num_chunks)
                chunk_grp = data['chunks'][strt_idx: end_idx]

                new_chunks.append({
                    "num" : data['chunks'][0]['num'],
                    "title" : chunk_grp[0]["title"],
                    "strt" : chunk_grp[0]["start"],
                    "end" : chunk_grp[-1]["end"],
                    "text" : " ".join(c["text"] for c in chunk_grp)
                 })
            
            os.makedirs("New_Jsons", exist_ok=True)
            with open(os.path.join("New_Jsons", filename), "w", encoding="utf-8") as json_file:
                json.dump({"chunks" : new_chunks, "text" : data['text']}, json_file, indent=5)