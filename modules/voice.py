from gtts import gTTS

def make_audio(text):
    file = "answer.mp3"
    tts = gTTS(text=text, lang="en")
    tts.save(file)
    return file