# services/model_def.py
from keras import layers, regularizers, optimizers, Model, Input

MAXLEN = 200  # mantenha aqui se quiser centralizar

def make_model(
    vocab_size,
    embedding_dim,
    n_classes,
    embedding_matrix=None,
    trainable_emb=False,
    units=128,
    dropout=0.5,
    rec_dropout=0.2,
    lr=1e-3,
):
    import keras
    inp = Input(shape=(MAXLEN,), dtype="int32", name="tokens")
    if embedding_matrix is not None:
        emb = layers.Embedding(
            input_dim=vocab_size + 1,
            output_dim=embedding_dim,
            weights=[embedding_matrix],
            trainable=trainable_emb,
            mask_zero=True,
            name="emb",
        )(inp)
    else:
        emb = layers.Embedding(
            input_dim=vocab_size + 1,
            output_dim=embedding_dim,
            trainable=True,
            mask_zero=True,
            name="emb",
        )(inp)

    x = layers.SpatialDropout1D(0.15)(emb)
    x = layers.Bidirectional(layers.GRU(units, return_sequences=True,
                                        dropout=dropout, recurrent_dropout=rec_dropout))(x)
    x = layers.Bidirectional(layers.GRU(units,
                                        dropout=dropout, recurrent_dropout=rec_dropout))(x)
    x = layers.Dropout(0.5)(x)
    out = layers.Dense(n_classes, activation="softmax", name="out",
                       kernel_regularizer=regularizers.l2(1e-4))(x)

    model = Model(inp, out, name="Emb_BiGRU_Softmax")
    opt = optimizers.Adam(learning_rate=lr)
    model.compile(optimizer=opt,
                  loss="sparse_categorical_crossentropy",
                  metrics=[keras.metrics.SparseCategoricalAccuracy(name="acc")])
    return model
