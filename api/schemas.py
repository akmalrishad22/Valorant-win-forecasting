from pydantic import BaseModel

class PredictRequest(BaseModel):
    team_a: str
    team_b: str
    maps: list[str]

class MapPrediction(BaseModel):
    map: str
    team_a_prob: float
    team_b_prob: float

class PredictResponse(BaseModel):
    results: list[MapPrediction]