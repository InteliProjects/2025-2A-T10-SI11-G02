# routes/predict.py
from fastapi import APIRouter
from services.conn import Conn
from services.rnn import DL_SINGLETON
from fastapi import Query, Body
from services.distance import DistanceModel
import pandas as pd

router = APIRouter()

@router.get("/prediction/{id}")
async def get_prediction(id: int):
    conn = Conn()
    # Protege contra SQL injection; se o seu Conn não parametriza, faça você:
    result = conn.run_query("SELECT OBSERVACAO_ART FROM arts WHERE NR_ART = %s LIMIT 1", (id,))
    if result:
        text = result[0].get("OBSERVACAO_ART", "") or ""
        print(f"Predicting for id={id}, text='{text[:30]}...'")
        pred = DL_SINGLETON.predict(text)
        return {"id": id, "prediction": pred}
    return {"message": "Art not found or query failed"}

@router.get("/prediction/proba/{id}")
async def get_prediction_proba(id: int):
    conn = Conn()
    result = conn.run_query("SELECT OBSERVACAO_ART FROM arts WHERE NR_ART = %s LIMIT 1", (id,))
    if result:
        text = result[0].get("OBSERVACAO_ART", "") or ""
        print(f"Predicting probabilities for id={id}, text='{text[:30]}...'")
        proba = DL_SINGLETON.predict_proba(text)
        return {"id": id, "probabilities": proba}
    return {"message": "Art not found or query failed"}

@router.post("/prediction/personalized")
async def post_personalized_prediction(
    text: str = Body(..., embed=True)
):
    pred = DL_SINGLETON.predict_proba(text)
    return {"text": text, "prediction": pred}

@router.post("/distance/prediction")
async def post_distance_prediction(
    nr_arts: list[int] = Body(..., embed=True)
):
    if not nr_arts:
        return {"message": "No NR_ARTs provided"}

    conn = Conn()
    format_strings = ','.join(['%s'] * len(nr_arts))
    query = f"""
    SELECT 
        NR_ART, CEP_PROF, CEP_OBRA, CIDADE_PROF, CIDADE_OBRA, 
        VL_PAGO, DT_REGISTRO_ART, UF_PROF, UF_OBRA
    FROM arts 
    WHERE NR_ART IN ({format_strings})
    """
    result = conn.run_query(query, tuple(nr_arts))
    if not result:
        return {"message": "No data found for the provided NR_ARTs"}

    df = pd.DataFrame(result)
    distance_model = DistanceModel(df)
    predictions = distance_model.predict()
    return {"predictions": predictions}


