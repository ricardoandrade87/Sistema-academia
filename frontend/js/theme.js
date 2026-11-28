const botao = document.getElementById("theme");
const html = document.documentElement;

function atualizarIcone() {
    const temaAtual = html.getAttribute("data-theme");

    botao.innerHTML = temaAtual === "dark"
        ? '<i data-lucide="moon"></i>'
        : '<i data-lucide="sun"></i>';

    lucide.createIcons();
}

botao.addEventListener("click", () => {
    const temaAtual = html.getAttribute("data-theme");

    const novoTema = temaAtual === "dark"
        ? "light"
        : "dark";

    html.setAttribute("data-theme", novoTema);

    localStorage.setItem("tema", novoTema);

    atualizarIcone();
});

atualizarIcone();