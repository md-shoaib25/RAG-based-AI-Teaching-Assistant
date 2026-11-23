import whisper
import json
import os

model = whisper.load_model("large-v2")

audios = os.listdir("Audios")

for audio in audios:
    num = audio.split("_")[0]
    title = audio.split("_")[1][:-4]
    print(num, title)

    result = model.transcribe(audio = f"Audios/{audio}",
    language = "hi",
    task = "translate",
    word_timestamps="false"
    )

    chunks = []
    for segment in result["segments"]:
        chunks.append({
        "num": num,
        "title": title,
        "id": segment["id"], 
        "start": segment["start"], 
        "end": segment["end"],
        "text": segment["text"]
        })
    metadata = {"chunks": chunks, "text": result["text"]}

    with open(f"Jsons/{audio}.json", "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
        print("Chunks file save successfully!")