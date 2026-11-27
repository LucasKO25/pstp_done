import whisper
import os
from datetime import datetime

model = whisper.load_model("base")

folder = r"C:\Users\HAVANNAH\Desktop\Sunday"

for file in os.listdir(folder):
    if file.endswith(".m4a"):
        audio_path = os.path.join(folder, file)
        
        start = datetime.now()
        print(f"[{start.strftime('%Y-%m-%d %H:%M:%S')}] Started: {file}")
        
        result = model.transcribe(audio_path)
        
        end = datetime.now()
        duration = end - start
        
        print(f"[{end.strftime('%Y-%m-%d %H:%M:%S')}] Finished: {file} (Duration: {duration})")
        
        output_path = os.path.splitext(audio_path)[0] + ".txt"
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(result["text"])

print("✅ All transcriptions complete!")
