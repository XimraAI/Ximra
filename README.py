# readme.py

readme_content = """# Ximra

**Ximra** is an AI model and assistant designed to help users explore words and generate creative stories. Unlike some AI tools, Ximra **does not perform math or complex calculations**, but it excels at giving users the **noun or adverb meaning of a word** and crafting **fun and imaginative stories**.

---

## Features

- **Story Generation**  
  Users can create stories by typing /story "Your prompt here" or /write "Your prompt here".  
  Ximra will generate a creative narrative based on the input.

- **Word Meaning Lookup**  
  Type a single word (e.g., run) and Ximra will provide the **noun or adverb meaning** in a readable sentence.

- **Conversational Responses**  
  Ximra can respond to common greetings like hi, hello, or how are you?.

- **About Command**  
  Typing /about shows detailed information about Ximra in a clear format.

---

## Usage

1. Run Ximra by executing the Python script:

\`\`\`bash
python ximra.py
\`\`\`

2. Interact with Ximra in the console:

\`\`\`text
>> hi
Ximra: Hi! How can I help you today?

>> /story "A wolf finding his home"
Ximra: Once upon a time, A wolf was trying to find something important but got caught in a storm...

>> happy
Ximra: As a adjective, 'happy' feeling or showing pleasure or contentment.

>> /about
Ximra: Ximra 1

Ximra 1 is like Transformers and Torch but better. Unfortunately, Ximra is sometimes off-topic and is used for searching nouns and adverbs. Ximra is planned to be better during the next days, such as managing to code, generating images, and enough to make anything!
\`\`\`

---

## Limitations

- Ximra **cannot perform math** or other calculations.  
- Ximra is primarily focused on **storytelling** and **word meanings**.  
- Some dictionary lookups may not always produce a perfectly natural sentence.  

---

## Planned Improvements

- Enhance story generation for more diverse and realistic narratives.  
- Expand Ximra’s understanding of language to create longer, richer content.  
- Future versions may include coding support or image generation.  

---

## License

This project is open for personal and educational use.
"""

# Write the README file
with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme_content)

print("README.md has been generated successfully!")
