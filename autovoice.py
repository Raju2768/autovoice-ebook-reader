import pyttsx3
import PyPDF2

def read_text_file(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()

def read_pdf(path):
    text = ""
    with open(path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

def speak_text(text):
    engine = pyttsx3.init()

    # Voice settings
    engine.setProperty("rate", 150)   # Speed
    engine.setProperty("volume", 1.0) # Volume

    # Read in chunks (prevents crash for large books)
    chunk_size = 1000
    for i in range(0, len(text), chunk_size):
        engine.say(text[i:i+chunk_size])
        engine.runAndWait()

def main():
    print("=== AutoVoice eBook Reader ===")
    file_path = input("Enter file path (.txt or .pdf): ")

    if file_path.endswith(".txt"):
        text = read_text_file(file_path)
    elif file_path.endswith(".pdf"):
        text = read_pdf(file_path)
    else:
        print("Unsupported file format")
        return

    print("Reading ebook...")
    speak_text(text)

if __name__ == "__main__":
    main()
