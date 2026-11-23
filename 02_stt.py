import whisper
import json
model = whisper.load_model("large-v2")

result = model.transcribe(
    audio = "lec-01-compiler-design-syllabus-discussion-for-competitive_4KKRji7z.mp3",
    language = "hi",
    task = "translate",
    word_timestamps="false"
)

result["segments"]
chunks = []
for segment in result["segments"]:
    chunks.append({
        "id": segment["id"], 
        "start": segment["start"], 
        "end": segment["end"],
        "text": segment["text"]
        })

with open("output1.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)