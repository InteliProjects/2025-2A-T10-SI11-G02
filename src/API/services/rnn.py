# services/predict.py
import os
import re
import joblib
import numpy as np
import tensorflow as tf
import gc
from keras.preprocessing.sequence import pad_sequences
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer
from nltk.tokenize import word_tokenize
from unidecode import unidecode
from gensim.models import Word2Vec
import nltk
from config import Config

# Faça os downloads uma vez
nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)

# --------- SUA ARQUITETURA (importe do seu módulo de treino) ----------
from services.model_def import make_model  # <-- crie este módulo com sua função make_model
# ----------------------------------------------------------------------

EXPORT_DIR = "exported_model"
WEIGHTS_PATH = os.path.join(EXPORT_DIR, "model.weights.h5")
ENCODER_PATH = os.path.join(EXPORT_DIR, "label_encoder.joblib")
WORD_INDEX_PATH = os.path.join(EXPORT_DIR, "word_index.joblib")
W2V_PATH = os.path.join(EXPORT_DIR, "word2vec.model")

# Garanta que bate com o treino
MAXLEN = 200               # <-- use o mesmo do treino
UNITS = 128                # idem (best_params)
DROPOUT = 0.5
REC_DROPOUT = 0.2
TRAINABLE_EMB = False
LR = 1e-3

def build_embedding_matrix(word_index, w2v_model):
    """Reconstrói a embedding_matrix idêntica à do treino."""
    embedding_dim = w2v_model.vector_size
    vocab_size = len(word_index)
    emb = np.zeros((vocab_size + 1, embedding_dim), dtype=np.float32)  # idx 0 = PAD/OOV
    for word, idx in word_index.items():
        if word in w2v_model.wv:
            emb[idx] = w2v_model.wv[word]
    return emb, vocab_size, embedding_dim

class RNNModel:
    def __init__(self,
                 make_model_fn,
                 make_model_kwargs,
                 weights_path=WEIGHTS_PATH,
                 encoder_path=ENCODER_PATH,
                 word_index_path=WORD_INDEX_PATH,
                 maxlen=MAXLEN):
        try:
            self.maxlen = maxlen
            
            self.label_encoder = joblib.load(encoder_path)
            self.word_index = joblib.load(word_index_path)

            # Pre-compile text preprocessing components for speed
            self.STOP_PT = set(stopwords.words("portuguese"))
            self.CUSTOM_STOP = {"rt", "via", "https", "http", "tá", "pra", "tô"}
            self.STOP_ALL = self.STOP_PT.union(self.CUSTOM_STOP)
            self.RE_KEEP_LETTERS = re.compile(r"[^a-zà-úçñA-ZÀ-ÚÇÑ ]+")
            self.STEMMER = RSLPStemmer()
            
            # Simple cache for predictions (limit size to avoid memory issues)
            self._prediction_cache = {}
            self._cache_max_size = Config.MODEL_CACHE_SIZE

            # Reconstrói a arquitetura com os MESMOS kwargs e carrega pesos
            self.model = make_model_fn(**make_model_kwargs)
            self.model.load_weights(weights_path)

            # Pré-compila uma vez (opcional, mas ajuda no 1º predict)
            self.model.predict(np.zeros((1, self.maxlen), dtype=np.int32), verbose=0)
            print("RNN model initialized successfully")
            
        except Exception as e:
            print(f"Error in RNNModel.__init__: {e}")
            import traceback
            traceback.print_exc()
            raise

    def preprocess_text(self, text: str,
                        do_lower=True,
                        remove_accents=False,
                        keep_letters_only=True,
                        remove_stop=True,
                        do_stem=True):
        if not isinstance(text, str):
            return []

        s = text
        if do_lower:
            s = s.lower()
        if remove_accents:
            s = unidecode(s)
        if keep_letters_only:
            s = self.RE_KEEP_LETTERS.sub(" ", s)
        tokens = word_tokenize(s, language="portuguese")
        if remove_stop:
            tokens = [t for t in tokens if t not in self.STOP_ALL and len(t) > 1]
        if do_stem:
            tokens = [self.STEMMER.stem(t) for t in tokens]
        return tokens

    def tokens_to_ids(self, tokens):
        return [self.word_index.get(t, 0) for t in tokens]

    def _get_cache_key(self, text):
        """Generate a simple cache key for the text"""
        return hash(text.strip().lower())
    
    def _manage_cache_size(self):
        """Keep cache size under control"""
        if len(self._prediction_cache) > self._cache_max_size:
            # Remove oldest entries (simple FIFO)
            keys_to_remove = list(self._prediction_cache.keys())[:len(self._prediction_cache) - self._cache_max_size + 100]
            for key in keys_to_remove:
                del self._prediction_cache[key]

    def predict(self, text):
        if not text or not isinstance(text, str) or not text.strip():
            return None
        
        # Check cache first
        cache_key = self._get_cache_key(text)
        if cache_key in self._prediction_cache:
            return self._prediction_cache[cache_key]['predict']
        
        tokens = self.preprocess_text(text)
        ids = self.tokens_to_ids(tokens)
        x = pad_sequences([ids], maxlen=self.maxlen, padding="post", truncating="post")
        pred = self.model.predict(x, verbose=0)[0]
        idx = int(np.argmax(pred))
        result = self.label_encoder.inverse_transform([idx])[0]
        
        # Cache the result
        self._prediction_cache[cache_key] = {'predict': result}
        self._manage_cache_size()
        
        return result
    
    def predict_proba(self, text):
        # deve retornar as 3 maiores probabilidades com labels e scores de 0 a 1 (frontend faz conversão para %)
        try:
            if not text or not isinstance(text, str) or not text.strip():
                return []
            
            # Check cache first
            cache_key = self._get_cache_key(text)
            if cache_key in self._prediction_cache and 'predict_proba' in self._prediction_cache[cache_key]:
                return self._prediction_cache[cache_key]['predict_proba']
            
            tokens = self.preprocess_text(text)
            ids = self.tokens_to_ids(tokens)
            x = pad_sequences([ids], maxlen=self.maxlen, padding="post", truncating="post")
            
            pred = self.model.predict(x, verbose=0)[0]
            
            top_indices = pred.argsort()[-3:][::-1]
            top_labels = self.label_encoder.inverse_transform(top_indices)
            top_scores = pred[top_indices].round(4).tolist()  # Keep as 0-1 values, not percentage
            
            result = [{"label": label, "score": score} for label, score in zip(top_labels, top_scores)]
            
            # Cache the result
            if cache_key not in self._prediction_cache:
                self._prediction_cache[cache_key] = {}
            self._prediction_cache[cache_key]['predict_proba'] = result
            self._manage_cache_size()
            
            return result
        except Exception as e:
            print(f"Error in predict_proba: {e}")
            return []

    def predict_batch(self, texts, chunk_size=None):
        """Optimize batch prediction by processing multiple texts in chunks"""
        if not texts:
            return []
        
        if chunk_size is None:
            chunk_size = Config.BATCH_CHUNK_SIZE
        
        print(f"Starting batch prediction for {len(texts):,} texts in chunks of {chunk_size:,}")
        
        # Filter valid texts and check cache
        valid_texts = []
        results = {}
        
        for i, text in enumerate(texts):
            if not text or not isinstance(text, str) or not text.strip():
                results[i] = []
                continue
            
            cache_key = self._get_cache_key(text)
            if cache_key in self._prediction_cache and 'predict_proba' in self._prediction_cache[cache_key]:
                results[i] = self._prediction_cache[cache_key]['predict_proba']
            else:
                valid_texts.append((i, text, cache_key))
        
        # Process uncached texts in chunks
        if valid_texts:
            total_chunks = (len(valid_texts) + chunk_size - 1) // chunk_size
            print(f"Processing {len(valid_texts)} uncached texts in {total_chunks} chunks")
            
            for chunk_idx in range(0, len(valid_texts), chunk_size):
                chunk = valid_texts[chunk_idx:chunk_idx + chunk_size]
                chunk_num = (chunk_idx // chunk_size) + 1
                
                print(f"Processing chunk {chunk_num}/{total_chunks} ({len(chunk)} texts)")
                
                indices, texts_to_process, cache_keys = zip(*chunk)
                
                # Preprocess all texts in chunk
                all_tokens = [self.preprocess_text(text) for text in texts_to_process]
                all_ids = [self.tokens_to_ids(tokens) for tokens in all_tokens]
                
                # Pad all sequences at once
                X = pad_sequences(all_ids, maxlen=self.maxlen, padding="post", truncating="post")
                
                # Single model prediction for chunk
                predictions = self.model.predict(X, verbose=0)
                
                # Process results for this chunk
                for idx, pred, cache_key in zip(indices, predictions, cache_keys):
                    top_indices = pred.argsort()[-3:][::-1]
                    top_labels = self.label_encoder.inverse_transform(top_indices)
                    top_scores = pred[top_indices].round(4).tolist()  # Keep as 0-1 values
                    
                    result = [{"label": label, "score": score} for label, score in zip(top_labels, top_scores)]
                    results[idx] = result
                    
                    # Cache the result
                    if cache_key not in self._prediction_cache:
                        self._prediction_cache[cache_key] = {}
                    self._prediction_cache[cache_key]['predict_proba'] = result
                
                # Clean up memory after each chunk
                del X, predictions, all_tokens, all_ids
                if Config.ENABLE_GARBAGE_COLLECTION:
                    gc.collect()
                
                # Manage cache size after each chunk
                self._manage_cache_size()
                
                print(f"Completed chunk {chunk_num}/{total_chunks}")
        
        print("Batch prediction completed")
        
        # Return results in original order
        return [results.get(i, []) for i in range(len(texts))]
    

# --------- Singleton carregado uma vez ---------
# Carrega W2V + word_index para montar embedding_matrix e iniciar o modelo
try:
    print("Loading RNN model components...")
    _word_index = joblib.load(WORD_INDEX_PATH)
    _w2v = Word2Vec.load(W2V_PATH)
    _embedding_matrix, _vocab_size, _embedding_dim = build_embedding_matrix(_word_index, _w2v)
    _label_encoder = joblib.load(ENCODER_PATH)
    
    # kwargs que REPLICAM o treino:
    _make_model_kwargs = dict(
        vocab_size=_vocab_size,
        embedding_dim=_embedding_dim,
        n_classes=len(_label_encoder.classes_),
        embedding_matrix=_embedding_matrix,
        trainable_emb=TRAINABLE_EMB,
        units=UNITS,
        dropout=DROPOUT,
        rec_dropout=REC_DROPOUT,
        lr=LR,
    )
    
    # Instância única para reuso
    DL_SINGLETON = RNNModel(
        make_model_fn=make_model,
        make_model_kwargs=_make_model_kwargs,
        weights_path=WEIGHTS_PATH,
        encoder_path=ENCODER_PATH,
        word_index_path=WORD_INDEX_PATH,
        maxlen=MAXLEN
    )
    
except Exception as e:
    print(f"Error initializing RNN model singleton: {e}")
    import traceback
    traceback.print_exc()
    # Create a dummy singleton to avoid import errors
    class DummyModel:
        def predict(self, text):
            return "Error: Model not loaded"
        def predict_proba(self, text):
            return [{"label": "Error", "score": 0.0}]
        def predict_batch(self, texts):
            return [[{"label": "Error", "score": 0.0}] for _ in texts]
    
    DL_SINGLETON = DummyModel()
