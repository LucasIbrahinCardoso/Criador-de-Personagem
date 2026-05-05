async function carregarPersonagem() {
    const parametros = new URLSearchParams(window.location.search);
    const nomeBusca = parametros.get('nome');

    if (!nomeBusca) {
        document.getElementById('nome-personagem').innerText = "Informe um nome na URL!";
        return;
    }

    const resposta = await fetch(`/api/personagem/${nomeBusca}`);
    const dados = await resposta.json();

    if (dados.erro) {
        document.getElementById('nome-personagem').innerText = dados.erro;
        return;
    }

    document.getElementById('nome-personagem').innerText = dados.nome;
    document.getElementById('pontos-totais').innerText = dados.pontos_totais;
    document.getElementById('pontos-gastos').innerText = dados.pontos_gastos;
    document.getElementById('pontos-restantes').innerText = dados.pontos_restantes;

    const listaSkills = document.getElementById('lista-skills');
    listaSkills.innerHTML = dados.habilidades.map(s => `<li>${s}</li>`).join('');

    const listaTraits = document.getElementById('lista-traits');
    listaTraits.innerHTML = dados.traits.map(t => `<li>${t}</li>`).join('');
}

carregarPersonagem()