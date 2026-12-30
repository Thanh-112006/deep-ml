import re

def tokenize(vocab, text, mode):
    """
    vocab: dict[str, int] containing '<|unk|>' and '<|endoftext|>'
    text: str (if mode='encode') or list[int] (if mode='decode')
    mode: 'encode' or 'decode'
    """
    if mode == "encode":
        raw_input = re.split(r"([,.:;?_!\"()']|--|\s)", text)
        raw_input = [x.strip() for x in raw_input if x.strip()]
        return [vocab.get(i, vocab["<|unk|>"]) for i in raw_input ]
    elif mode == "decode":
        inversed_vocab = {v: k for k,v in vocab.items()}
        t = " ".join(inversed_vocab[i] for i in text)
        t = re.sub(r'\s+([,.?!"()\'])', r'\1', t)
        return t


    