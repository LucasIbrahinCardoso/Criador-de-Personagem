from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import database
from logic import PersonagemBase, Skill, Trait
import models
from database import engine
from fastapi.responses import HTMLResponse



app = FastAPI(
    title="Criador de Personagem",
    description="Ainda tô testando",
    version="0.1.0"
)

models.Base.metadata.create_all(bind=engine)

db_fake = {
    "Jorhe" : PersonagemBase(nome="Jorhe", pontos_iniciais=100),
    "Aragorn" : PersonagemBase("Aragorn")
}

db_fake["Aragorn"].comprar_skill(Skill("Corte", "Ataque", 20))
db_fake["Jorhe"].comprar_trait(Trait("Sabido", "Passiva", 30))



@app.get('/teste')
def testar_conexao():
    try:
        connection = database.engine.connect()
        connection.close()
        return {"status": "Conectado ao MySQL com sucesso!"}
    except Exception as e:
        return {"status": "Erro na conexão", "detalhes": str(e)}



@app.get("/api/personagem/{nome}")
def buscar_personagem(nome: str):
    heroi = db_fake.get(nome)
    if not heroi:
        return {"erro": "Personagem não encontrado"}
    
    return {
        "nome": heroi.nome,
        "pontos_totais": heroi.pontos_totais,
        "pontos_gastos": heroi.pontos_gastos,
        "pontos_restantes": heroi.pontos_restantes,
        "habilidades": [s.nome for s in heroi.skills],
        "traits": [t.nome for t in heroi.traits]
    }

app.mount("/static", StaticFiles(directory="static"), name="static")



@app.get('/personagem-exemplo')
def ver_personagem():
    o_coiso = PersonagemBase("O Coiso")

    coisador = Skill("Coisador Impactante", "Com este negócio você coisa o treco.", 5)
    coisante = Trait("Coisante Intenso", "A pessoa é apta a coisar o coiso fortemente sempre que precisar", 5)

    o_coiso.comprar_skill(coisador)
    o_coiso.comprar_trait(coisante)

    return {
        "Nome" : o_coiso.nome,
        "Pontos Restante" : o_coiso.pontos_restantes,
        "Habilidades" : [skill.nome for skill in o_coiso.skills],
        "Características" : [trait.nome for trait in o_coiso.traits]
    }


@app.get("/", response_class=HTMLResponse)
def pag_inicial():
    with open("static/hub.html", encoding="UTF-8") as hub:
        return hub.read()