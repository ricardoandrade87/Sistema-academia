const tema = localStorage.getItem("tema") || "dark";
document.documentElement.setAttribute("data-theme", tema);

const botao = document.getElementById("theme");
const html = document.documentElement;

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

window.addEventListener("DOMContentLoaded", atualizarIcone);