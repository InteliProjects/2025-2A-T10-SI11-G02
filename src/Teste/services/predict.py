from services.load_models import model, word_index, config, classes
from services.pre_processing import preprocess_text
from tensorflow.keras.preprocessing.sequence import pad_sequences
import numpy as np

MAXLEN = config['MAXLEN']
PAD_ID = config['PAD_ID']

def tokens_to_id(tokens, oov_id = PAD_ID):
    return [word_index.get(t, oov_id) for t in tokens]

def encode_texts(texts):
    seqs = [tokens_to_id(preprocess_text(text)) for text in texts]
    return pad_sequences(seqs, maxlen=MAXLEN, padding='post', value=PAD_ID)

def encode_tokens(list_of_tokens):
    seqs = [tokens_to_id(tokens) for tokens in list_of_tokens]
    return pad_sequences(seqs, maxlen=MAXLEN, padding='post', value=PAD_ID)

def predict_top_k_from_text(text, k=5, min_pct=7.5):
    encoded = encode_texts([text])
    preds = model.predict(encoded)
    probs = preds[0]
    total = np.sum(probs)
    top_k = probs.argsort()[-k:][::-1]
    results = []
    for i in top_k:
        pct = (probs[i] / total) * 100
        if pct >= min_pct and classes[i] != "OUTRAS":
            results.append((classes[i], probs[i]))
    return results

def predict_label_from_text(texts, threshold=None, fallback_label = "OUTRAS"):
    X = encode_texts(texts)
    probs = model.predict(X, verbose=0)
    idx = np.argmax(probs, axis=1)
    conf = probs[np.arange(len(texts)), idx]
    labels = [classes[i] for i in idx]
    if threshold is not None:
        labels = [lbl if c >= threshold else fallback_label for lbl, c in zip(labels, conf)]
    return labels, conf.tolist()
