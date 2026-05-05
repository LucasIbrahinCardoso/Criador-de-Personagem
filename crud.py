from sqlalchemy.orm import Session
import models, schemas

def get_personagem_by_nome(db: Session, nome: str):
    return db.query(models.PersonagemModel).filter(models.PersonagemModel.nome == nome).first()

def criar_personagem(db: Session, personagem: schemas.PersonagemSchema):
    db_personagem = models.PersonagemModel(
        nome=personagem.nome, 
        pontos_totais=personagem.pontos_totais
    )
    db.add(db_personagem)
    db.commit()
    db.refresh(db_personagem)
    return db_personagem