
const formulario = document.getElementById("form-calculadora");

const opcaoSalvar = document.getElementById("opcao-salvar");
const botaoSalvar = document.getElementById("botao-salvar");
const nomeSimulacao = document.getElementById("nome-simulacao");
const listaSimulacoes = document.getElementById("lista-simulacoes");

let ultimaSimulacao = null;


// Formatação de valores monetários
function formatarMoeda(valor) {
    return valor.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL"
    });
}


// CAPTURAR E CALCULAR INVESTIMENTO
formulario.addEventListener("submit", async function(event) {

    event.preventDefault();

    const dados = {
        aporte_inicial: document.getElementById("aporte-inicial").value,
        aporte_mensal: document.getElementById("aporte-mensal").value,
        taxa: document.getElementById("taxa").value,
        periodicidade: document.getElementById("periodicidade").value,
        periodo: document.getElementById("periodo").value,
        unidade_periodo: document.getElementById("unidade-periodo").value
    };

    try {

        const resposta = await fetch("/calcular", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(dados)
        });

        const resultado = await resposta.json();

        if (!resposta.ok) {
            alert(resultado.erro || "Erro ao calcular.");
            return;
        }

        // Atualizar resultados
        document.getElementById("total-investido").textContent =
            formatarMoeda(resultado.total_investido);

        document.getElementById("juros-acumulados").textContent =
            formatarMoeda(resultado.juros_acumulados);

        document.getElementById("patrimonio-final").textContent =
            formatarMoeda(resultado.patrimonio_final);

        // Guardar os dados da simulação atual
        ultimaSimulacao = dados;

        // Mostrar opção de salvar
        opcaoSalvar.hidden = false;

    } catch (erro) {

        console.error(erro);
        alert("Não foi possível conectar ao servidor.");

    }

});


// SALVAR SIMULAÇÃO
botaoSalvar.addEventListener("click", async function() {

    if (!ultimaSimulacao) {
        alert("Realize um cálculo antes de salvar.");
        return;
    }

    const nome = nomeSimulacao.value.trim();

    if (!nome) {
        alert("Digite um nome para a simulação.");
        return;
    }

    const dados = {
        ...ultimaSimulacao,
        nome: nome
    };

    try {

        const resposta = await fetch("/simulacoes", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(dados)
        });

        const resultado = await resposta.json();

        if (!resposta.ok) {
            alert(resultado.erro || "Erro ao salvar.");
            return;
        }

        alert(resultado.mensagem);

        nomeSimulacao.value = "";

        // Atualizar lista de simulações
        carregarSimulacoes();

    } catch (erro) {

        console.error(erro);
        alert("Não foi possível salvar a simulação.");

    }

});


// LISTAR SIMULAÇÕES SALVAS
async function carregarSimulacoes() {

    try {

        const resposta = await fetch("/simulacoes");
        const simulacoes = await resposta.json();

        listaSimulacoes.innerHTML = "";

        if (simulacoes.length === 0) {
            listaSimulacoes.innerHTML =
                "<p>Nenhuma simulação salva ainda.</p>";
            return;
        }

        simulacoes.forEach(simulacao => {

            const item = document.createElement("div");
            item.className = "resultado-item";

            const titulo = document.createElement("h3");
            titulo.textContent = simulacao.nome;

            const botaoEditar = document.createElement("button");

            botaoEditar.textContent = "Editar";

            botaoEditar.addEventListener("click", async function() {

                const novoNome = prompt(
                    "Digite o novo nome da simulação:",
                    simulacao.nome
                );

                if (novoNome === null || novoNome.trim() === "") {
                    return;
                }

                const resposta = await fetch(`/simulacoes/${simulacao.id}`, {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        nome: novoNome.trim()
                    })
                });

                const resultado = await resposta.json();

                if (!resposta.ok) {
                    alert(resultado.erro || "Erro ao editar.");
                    return;
                }

                alert(resultado.mensagem);

                carregarSimulacoes();

            });

            const patrimonio = document.createElement("p");
            patrimonio.textContent =
                formatarMoeda(simulacao.patrimonio_final);

            const detalhes = document.createElement("p");
            detalhes.textContent =
                `Investimento inicial: ${formatarMoeda(simulacao.aporte_inicial)}`;

            const botaoExcluir = document.createElement("button");

            botaoExcluir.textContent = "Excluir";

            botaoExcluir.addEventListener("click", async function() {

                const confirmar = confirm(
                    `Deseja excluir a simulação "${simulacao.nome}"?`
                );

                if (!confirmar) {
                    return;
                }

                const resposta = await fetch(`/simulacoes/${simulacao.id}`, {
                    method: "DELETE"
                });

                const resultado = await resposta.json();

                if (!resposta.ok) {
                    alert(resultado.erro || "Erro ao excluir.");
                    return;
                }

                alert(resultado.mensagem);

                carregarSimulacoes();

            });

            item.appendChild(titulo);
            item.appendChild(patrimonio);
            item.appendChild(detalhes);
            item.appendChild(botaoExcluir);
            item.appendChild(botaoEditar);

            listaSimulacoes.appendChild(item);

        });

    } catch (erro) {

        console.error(erro);

        listaSimulacoes.innerHTML =
            "<p>Erro ao carregar as simulações.</p>";

    }

}


// CARREGAR SIMULAÇÕES AO ABRIR A PÁGINA
carregarSimulacoes();
