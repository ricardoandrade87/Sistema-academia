import { initializeApp } from "https://www.gstatic.com/firebasejs/13.4.0/firebase-app.js"; //inicializa o firebase
import { getAuth } from "https://www.gstatic.com/firebasejs/13.4.0/firebase-auth.js"; //autoriza a autenticação

  const firebaseConfig = {
    apiKey: "AIzaSyD6LxykEzY7zvgs1blJX8QyO9LShnp60CU", //chave da API
    authDomain: "styllu-login.firebaseapp.com", //domínio utilizado durante os fluxos de autenticação
    projectId: "styllu-login", //identificador do projeto
    storageBucket: "styllu-login.firebasestorage.app", //local de armazenamento dos arquivos 
    messagingSenderId: "874926069757", //identificador utilizado pelo FCM (serviço responsável pelo envio de notificações)
    appId: "1:874926069757:web:cc5b60d079ea368036ab94", //identificador da aplicação
    measurementId: "G-VEDFR55NLJ" //identificador utilizado pelo google analytics
  };
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);

export { auth };