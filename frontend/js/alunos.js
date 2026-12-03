document.addEventListener("DOMContentLoaded", () =>{
    const btns = document.querySelectorAll(".cadastro");
    const tela = document.getElementById("tela");
    const fechar = document.getElementById("fechar");
    
    btns.forEach(btn =>{
        btn.addEventListener("click", () =>{
            tela.classList.add("ativo");
        })
    })

    fechar.addEventListener("click", () =>{
        tela.classList.remove("ativo")
    })
});