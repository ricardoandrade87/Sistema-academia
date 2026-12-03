document.addEventListener("DOMContentLoaded", () => {
    const btnSair = document.getElementById("sair");//botão de logout
    const btns  = document.querySelectorAll("[ data-link]");//demais botões

    btns.forEach(link =>{
        if(window.location.pathname.endsWith("/"+ link.dataset.link)){
            link.disabled = true;
            return;
        }
        link.addEventListener("click", () => {
            console.log("click")
            window.location.href = link.dataset.link
        })
    })



    if (btnSair) {
        btnSair.addEventListener("click", () => {
            if(!window.confirm("Deseja realmente sair?")){
                return;
            }
            localStorage.removeItem("professorLogado");
            window.location.href = "login.html";
        });
    }
});