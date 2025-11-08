import requests

def get_word_meaning(word):
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
    try:
        response = requests.get(url)
        data = response.json()

        if isinstance(data, dict) and data.get("title") == "No Definitions Found":
            print("❌ Word not found. Try another one.")
            return

        print(f"\n📘 Word: {data[0]['word']}")
        phonetic = data[0].get('phonetic', '')
        if phonetic:
            print(f"🔊 Pronunciation: {phonetic}")

        meaning = data[0]["meanings"][0]
        part_of_speech = meaning["partOfSpeech"]
        definition = meaning["definitions"][0]["definition"]
        example = meaning["definitions"][0].get("example", "—")

        print(f"🧩 Part of Speech: {part_of_speech}")
        print(f"💡 Meaning: {definition}")
        print(f"🗣️ Example: {example}")

    except Exception as e:
        print("⚠️ Error fetching data:", e)

def main():
    print("=== English Vocabulary ===")
    while True:
        word = input("\nEnter a word (or 'exit' to quit): ").strip()
        if word.lower() == "exit":
            print("👋 Exiting program. Keep learning!")
            break
        elif word:
            get_word_meaning(word)
        else:
            print("Please enter a valid word.")

if __name__ == "__main__":
    main()
