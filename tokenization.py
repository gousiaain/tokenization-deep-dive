from transformers import BertTokenizer, GPT2Tokenizer

# Load tokenizers
print("Loading tokenizers...")
bert_tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
gpt2_tokenizer = GPT2Tokenizer.from_pretrained('gpt2')
print("Done!\n")

# Test sentences
sentences = [
    "I love coding!",
    "Tokenization is fascinating.",
    "unhappiness",
    "ehat do you want?",   # typo on purpose!
    "ChatGPT is amazing."
]

print("-" * 50)
for sentence in sentences:
    bert_tokens = bert_tokenizer.tokenize(sentence)
    gpt2_tokens = gpt2_tokenizer.tokenize(sentence)
    
    print(f"Text: {sentence}")
    print(f"BERT tokens: {bert_tokens}")
    print(f"GPT2 tokens: {gpt2_tokens}")
    print(f"BERT count: {len(bert_tokens)} | GPT2 count: {len(gpt2_tokens)}")
    print()