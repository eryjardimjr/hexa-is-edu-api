from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from typing import Dict

app = FastAPI(
    title="HEXA-IS EDU API",
    version="1.0.0",
    description="API para análise de políticas públicas educacionais com base no framework HEXA-IS EDU"
)

class AnalysisResponse(BaseModel):
    policy_name: str
    scores: Dict[str, float]
    overall_score: float
    gauge_band: str
    summary: str

@app.get("/")
def root():
    return {"message": "HEXA-IS EDU API online"}

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_document(file: UploadFile = File(...)):
    content = await file.read()
    filename = file.filename

    # Aqui entraremos depois com sua lógica real de análise.
    # Neste momento, vamos devolver um exemplo fixo só para a integração funcionar.
    scores = {
        "clareza_estrategica": 3.0,
        "coerencia_interinstitucional": 2.0,
        "capacidade_regulatoria_adaptativa": 2.0,
        "intensidade_inovacao_pedagogica": 3.0,
        "integracao_tecnologica": 3.0,
        "transferencia_conhecimento": 2.0,
        "eficiencia_recursos": 2.0,
        "reducao_impacto": 2.0,
        "regeneracao": 1.0,
        "inclusao": 3.0,
        "equidade_territorial": 2.0,
        "desenvolvimento_competencias": 3.0,
        "efetividade_execucao": 2.0,
        "monitoramento": 2.0,
        "escalabilidade": 2.0,
    }

    overall_score = round(sum(scores.values()) / len(scores), 2)

    if overall_score <= 1.5:
        gauge_band = "crítico"
    elif overall_score <= 2.5:
        gauge_band = "insuficiente"
    elif overall_score <= 3.5:
        gauge_band = "adequado"
    elif overall_score <= 4.5:
        gauge_band = "avançado"
    else:
        gauge_band = "referência"

    return AnalysisResponse(
        policy_name=filename,
        scores=scores,
        overall_score=overall_score,
        gauge_band=gauge_band,
        summary="Análise preliminar gerada pela API. Substitua esta lógica pelo motor completo do HEXA-IS EDU."
    )