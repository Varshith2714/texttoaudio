import whisper
import json
from textblob import TextBlob

# 1. Load Whisper model
model = whisper.load_model("base")

# 2. Transcribe the audio
result = model.transcribe("temp_audio.wav")
text = result["text"]

# Save transcript
with open("transcript.txt", "w", encoding="utf-8") as f:
    f.write(text)

# 3. Basic Keyword Extraction
keywords = list(set([word.lower() for word in text.split() if len(word) > 4]))

# 4. Sentiment Analysis
blob = TextBlob(text)
sentiment = {
    "polarity": blob.sentiment.polarity,  # -1 (negative) → +1 (positive)
    "subjectivity": blob.sentiment.subjectivity  # 0 (objective) → 1 (subjective)
}

# 5. Save analysis
analysis_data = {
    "keywords": keywords,
    "sentiment": sentiment
}

with open("analysis.json", "w", encoding="utf-8") as f:
    json.dump(analysis_data, f, indent=4)

print("✅ Transcription saved to transcript.txt")
print("✅ Analysis saved to analysis.json")
