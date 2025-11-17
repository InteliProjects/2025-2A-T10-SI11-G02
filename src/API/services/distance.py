from keras import layers, regularizers, optimizers, Model, Input
from services.check_cep import compute_distances_using_centroids
import pandas as pd
import math
    

class DistanceModel:
    def __init__(self, df):
        self.df = df.copy()
        self.df = compute_distances_using_centroids(self.df)
        
        # Convert to string to avoid categorical comparison issues
        cidade_prof = self.df["CIDADE_PROF"].astype(str)
        cidade_obra = self.df["CIDADE_OBRA"].astype(str)
        self.df["same_city"] = (cidade_prof == cidade_obra).astype(int)
        
        self.df["log_vl_pago"] = self.df["VL_PAGO"].apply(lambda x: math.log1p(x) if pd.notnull(x) else 0)

        if "DT_REGISTRO_ART" in self.df.columns:
            self.df["reg_month"] = pd.to_datetime(self.df["DT_REGISTRO_ART"], dayfirst=True, errors="coerce").dt.month.fillna(0).astype(int)
        else:
            self.df["reg_month"] = 0



        self.input_data = self.df[["DISTANCIA_KM"]]

        model_path = "exported_model/best_distance_model.h5"
        self.model = self.build_model()
        self.model.load_weights(model_path)

    def build_model(self):
        from keras.models import Sequential
        from keras.layers import Dense, Dropout
        model = Sequential()
        model.add(Dense(32, input_dim=1, activation="relu"))
        model.add(Dropout(0.15))
        model.add(Dense(16, activation="relu"))
        model.add(Dropout(0.10))
        model.add(Dense(1, activation="sigmoid"))
        model.compile(optimizer=optimizers.Adam(learning_rate=0.01), loss="binary_crossentropy", metrics=["accuracy"])
        return model
    
    def predict(self):
        predictions = self.model.predict(self.input_data)
        # retornar dict com NR_ART e a predição
        results = []
        for nr_art, pred in zip(self.df["NR_ART"], predictions):
            results.append({"NR_ART": nr_art, "prediction": float(pred[0])})
        return results