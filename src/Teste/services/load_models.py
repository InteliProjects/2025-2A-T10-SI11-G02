import json
from tensorflow.keras.models import load_model
from gensim.models import KeyedVectors
import os
from keras.models import model_from_json
from tensorflow.keras.optimizers import Adam

# Carrega arquitetura
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "artefatos_modelo_v1"))
with open(os.path.join(BASE_DIR, "modelo_texto_architecture.json"), "r") as f:
    model_json = f.read()

model = model_from_json(model_json)

# Compila o modelo
model.compile(
    optimizer=Adam(1e-3),
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Carrega os pesos
model.load_weights(os.path.join(BASE_DIR, "modelo_texto.weights.h5"))

with open(os.path.join(BASE_DIR, "class_weight.json")) as f:
    class_weights = json.load(f)

with open(os.path.join(BASE_DIR, "config.json")) as f:
    config = json.load(f)

# ...existing code...
with open(os.path.join(BASE_DIR, "classes.json"), encoding="utf-8") as f:
    classes = json.load(f)
# ...existing code...

with open(os.path.join(BASE_DIR, "word_index.json")) as f:
    word_index = json.load(f)

