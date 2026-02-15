import json

class Tokenizer:
    def __init__(self, vocab_file):
        with open(vocab_file, 'r') as f:
            self.vocab = json.load(f)
        self.reverse_vocab = {v: k for k, v in self.vocab.items()}

    def encode(self, text):
        tokens = []
        for word in text.split():
            i=0
            while i < len(word):
                found = False
                for j in range(len(word), i, -1):
                    subword = word[i:j]
                    if subword in self.vocab:
                        tokens.append(self.vocab[subword])
                        i = j
                        found = True
                        break
                if not found:
                    tokens.append(self.vocab.get('[UNK]', 0))
                    i += 1

    def detokenize(self, tokens):
        chars = []
        for token in tokens:
            if token in self.inv_vocab:
                chars.append(self.inv_vocab[token])
            else:
                chars.append('[UNK]')
        return ''.join(chars)