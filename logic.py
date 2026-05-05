class Skill:
    def __init__(self, nome, descricao, custo=int()):
        self.nome = nome
        self.custo = custo
        self.descri = descricao

class Trait:
    def __init__(self, nome, descricao, custo=int()):
        self.nome = nome
        self.custo = custo
        self.descricao = descricao

class PersonagemBase:
    def __init__(self, nome, pontos_iniciais=100):
        self.nome = nome
        self.pontos_totais = pontos_iniciais
        self.skills = []
        self.traits = []

    def comprar_skill(self, skill: Skill):
        if self.pontos_restantes >= skill.custo:
            self.skills.append(skill)
            return True, f"Skill {skill.nome} adquirida!"
        return False, "Pontos insuficientes."
    
    def comprar_trait(self, trait: Trait):
        if self.pontos_restantes >= trait.custo:
            self.traits.append(trait)
            return True, f"Trait {trait.nome} adquirida!"
        return False, "Pontos insuficientes."
    
    @property
    def pontos_gastos(self):
        return (sum(skill.custo for skill in self.skills) + sum(trait.custo for trait in self.traits))
    @property
    def pontos_restantes(self):
        return self.pontos_totais - self.pontos_gastos
