# What If You Type 'ehat' Instead of 'what'? A Deep Dive into Tokenization

![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Transformers-yellow?style=flat-square&logo=huggingface)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)

> Exploring how BERT and GPT-2 tokenize text differently and what actually happens when you make a typo.

---

## What Is This?

When you type into ChatGPT or any AI model, it doesn't read your words the way you do. It breaks your text into **tokens** — small pieces converted into numbers. But what happens when you misspell a word? Does the model still understand you?

This project compares how two of the most popular language models — **BERT** and **GPT2** — tokenize the same sentences, including deliberate typos, to reveal how differently they interpret language under the hood.

---

## Key Features

- 🔍 **Side-by-side tokenization** — compare BERT and GPT2 on the same sentences
- 🧠 **Typo analysis** — see exactly how models handle misspelled words
- 📊 **Token count comparison** — understand which model is more efficient
- 🔤 **Subword breakdown** — visualise how unknown words get split into pieces
- 💡 **Real insights** — understand why tokenization matters for model performance

---

## Quick Start
```bash
# Clone the repo
git clone https://github.com/gousiaain/tokenization-deep-dive

# Navigate to folder
cd tokenization-deep-dive

# Install dependencies
pip install transformers tokenizers

# Run
python tokenization.py
```

---

## Example Output
Text: ehat do you want?
BERT tokens: ['eh', '##at', 'do', 'you', 'want', '?']
GPT2 tokens: ['e', 'hat', 'Ġdo', 'Ġyou', 'Ġwant', '?']
BERT count: 6 | GPT2 count: 6
Neither model recognises "ehat" as a word — it gets split into subword pieces, showing how typos affect tokenization!

---

## What I Learned

- How BERT uses `##` to mark subword continuations
- How GPT2 uses `Ġ` to track spaces between words
- Why typos increase token count and confuse models
- The difference between BPE (GPT2) and WordPiece (BERT) tokenization
- Why spell checking before tokenization matters in real applications

---

## Repo Structure
tokenization-deep-dive/
├── tokenization.py      # Main comparison script
└── README.md            # Project documentation
---

## Roadmap

- [x] Compare BERT vs GPT2 tokenization
- [x] Analyse typo handling
- [x] Compare token counts
- [ ] Add SentencePiece tokenizer comparison
- [ ] Visualise token counts with matplotlib
- [ ] Test with multilingual sentences

---

## Note

Built as part of my **3-month self-directed AI/ML learning journey** (Week 4). Developed with guidance from AI assistance (Claude).

---

## License

MIT © [gousiaain](https://github.com/gousiaain)