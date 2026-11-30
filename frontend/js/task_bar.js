//botão de logout
const logout= document.getElementById("sair");  
logout.addEventListener("click", () =>{
    /*if(!localStorage.getItem("professorLogado")){
        window.alert("Nenhum usuário está logado.")
        return;
    }*/

    if(!window.confirm("Deseja realmente sair?")){
        return;
    }

    localStorage.removeItem("professorLogado");
    window.location.replace("./login.html");
});