
const botao = document.getElementById("theme");
const html = document.documentElement;

// Recupera o tema salvo ou utiliza o tema claro como padrão.
function carregarTema() {
    const temaSalvo = localStorage.getItem("tema");

    const temaInicial = temaSalvo === "dark" ? "dark" : "light";

    html.setAttribute("data-theme", temaInicial);

    atualizarIcone();
}

// Atualiza o ícone do botão.
function atualizarIcone() {
    if (!botao) return;

    const temaAtual = html.getAttribute("data-theme");

    botao.innerHTML = temaAtual === "dark"
        ? '<i data-lucide="moon"></i>'
        : '<i data-lucide="sun"></i>';

    if (typeof lucide !== "undefined") {
        lucide.createIcons();
    }
}

// Alterna entre os temas.
if (botao) {
    botao.addEventListener("click", () => {
        const temaAtual = html.getAttribute("data-theme");

        const novoTema = temaAtual === "dark"
            ? "light"
            : "dark";

        html.setAttribute("data-theme", novoTema);

        localStorage.setItem("tema", novoTema);

        atualizarIcone();
    });
}

// Inicializa o tema quando a página estiver pronta.
window.addEventListener("DOMContentLoaded", carregarTema);
    