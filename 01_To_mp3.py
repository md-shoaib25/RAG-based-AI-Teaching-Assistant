import os
import subprocess

files = os.listdir("videos")
for file in files:
    vid_num = file.split("_")[0]
    vid_name = file.split("_")[1].strip(".mp4")
    #subprocess.run(["ffmpeg", "-i", f"Videos/{file}", f"Audios/{vid_num}_{vid_name}.mp3"])