import requests

class Ximra:
    def __init__(self):
        self.base_url = "https://api.dictionaryapi.dev/api/v2/entries/en/"
        self.conversation_responses = {
            "hi": "Hi! How can I help you today?",
            "hello": "Hello! How can I assist you?",
            "hey": "Hey there! What can I do for you?",
            "good morning": "Good morning! How are you?",
            "good afternoon": "Good afternoon! How can I help?",
            "good evening": "Good evening! What can I do for you?",
            "how are you": "I'm Ximra, your AI assistant! How are you?",
            "thank you": "You're welcome!",
            "bye": "Goodbye! Talk to you later!"
        }

    def generate_story(self, prompt):
        if prompt.startswith('"') and prompt.endswith('"'):
            prompt = prompt[1:-1]

        words = prompt.split()
        hero = words[0] if words else "Someone"

        events = [
            f"{hero} was trying to find something important but got caught in a storm.",
            f"{hero} wandered through forests and mountains until they discovered a secret path.",
            f"Suddenly, {hero} found a mysterious object that changed everything.",
            f"After many trials, {hero} finally found what they were looking for.",
            f"In the end, {hero} returned home and lived happily ever after."
        ]
        story = "Once upon a time, " + " ".join(events)
        return story

    def think(self, prompt):
        prompt_lower = prompt.strip().lower()
        response = ""

        if prompt_lower.startswith("/write") or prompt_lower.startswith("/story"):
            try:
                quote_start = prompt.index('"')
                quote_end = prompt.rindex('"')
                story_prompt = prompt[quote_start:quote_end+1]
                response = self.generate_story(story_prompt)
            except ValueError:
                response = 'Please provide a story prompt in quotes like /story "Your story here".'

        elif prompt_lower.startswith("/about"):
            about_title = "Ximra 1"
            about_text = (
                "Ximra 1 is like Transformers and Torch but better. "
                "Unfortunately, Ximra is sometimes off-topic and is used for searching nouns and adverbs. "
                "Ximra is planned to be better during the next days, such as managing to code, generating images, "
                "and enough to make anything!"
            )
            response = f"{about_title}\n\n{about_text}"

        elif prompt_lower in self.conversation_responses:
            response = self.conversation_responses[prompt_lower]

        elif "commut" in prompt_lower and ("x" in prompt_lower or "*" in prompt_lower):
            try:
                numbers = [int(s) for s in prompt_lower.split() if s.isdigit()]
                if len(numbers) == 2:
                    a, b = numbers
                    result = a * b
                    response = f"Using the commutative property, {a} × {b} = {b} × {a} = {result}."
                else:
                    response = "I couldn't calculate that."
            except Exception:
                response = "I couldn't calculate that."

        elif len(prompt_lower.split()) == 1:
            word = prompt_lower
            try:
                res = requests.get(f"{self.base_url}{word}", timeout=5)
                if res.status_code == 200:
                    data = res.json()
                    if isinstance(data, list) and len(data) > 0:
                        entry = data[0]
                        meanings = entry.get("meanings", [])
                        sentences = []
                        for meaning in meanings:
                            part_of_speech = meaning.get("partOfSpeech", "")
                            for d in meaning.get("definitions", []):
                                definition = d.get("definition", "")
                                if definition:
                                    sentence = f"As a {part_of_speech}, '{word}' {definition[0].lower() + definition[1:]}."
                                    sentences.append(sentence)
                        response = " ".join(sentences[:2]) if sentences else f"Sorry, couldn't make a sentence for '{word}'."
                    else:
                        response = f"I couldn't find anything useful for '{word}'."
                else:
                    response = f"Sorry, I couldn't find information about '{word}'."
            except Exception:
                response = f"I couldn't reach the dictionary for '{word}'."

        else:
            response = "That's an interesting question! I might need more details to answer."

        return f"Ximra: {response}"

if __name__ == "__main__":
    ximra = Ximra()
    print("Type something to talk to Ximra (type 'quit' to exit):")

    while True:
        user_input = input(">> ")
        if user_input.lower() in ("quit", "exit"):
            break
        print(ximra.think(user_input))
