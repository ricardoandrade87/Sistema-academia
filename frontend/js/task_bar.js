//configuração dos botões da página de tarejas
import {auth} from "../firebase/firebase.js";
import {signOut} from "https://www.gstatic.com/firebasejs/13.4.0/firebase-auth.js"; //função de logout

document.getElementById("sair").addEventListener("click", async () =>{
    await signOut(auth);
    window.location.href = "login.html";
});