from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class PersonagemModel(Base):
    __tablename__ = "personagens"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(50), unique=True, index=True)
    pontos_totais = Column(Integer, default=100)

    skills = relationship("SkillModel", back_populates="dono")

class SkillModel(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100))
    custo = Column(Integer)
    descricao = Column(String(255))

    personagem_id = Column(Integer, ForeignKey("personagens.id"))

    dono = relationship("PersonagemModel", back_populates="skills")