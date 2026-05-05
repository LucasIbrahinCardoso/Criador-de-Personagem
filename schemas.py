from pydantic import BaseModel
from typing import List

class SkillSchema(BaseModel):
    nome: str
    custo: int
    descricao: str

    class Config:
        from_attributes = True

class PersonagemSchema(BaseModel):
    nome: str
    pontos_totais: int
    skills: List[SkillSchema] = []

    class Config:
        from_attributes = True