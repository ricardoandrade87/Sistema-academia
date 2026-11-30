//comando para exibição do nome do professor na tela home
const  professor = JSON.parse(localStorage.getItem("professorLogado"));
if(professor){
    document.getElementById("nomeProfessor").textContent = `${professor.nome}!`;
}