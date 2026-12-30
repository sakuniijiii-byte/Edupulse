// DR. NK SHARMA MASTERCLASS — FIREBASE CONFIGURATION
const firebaseConfig = {
  apiKey: "AIzaSyB5szpeGq2rbJhZdRemA57SpaKkk-Wbzx0",
  authDomain: "dr-nk-sharma-masterclass-d9ae4.firebaseapp.com",
  projectId: "dr-nk-sharma-masterclass-d9ae4",
  storageBucket: "dr-nk-sharma-masterclass-d9ae4.firebasestorage.app",
  messagingSenderId: "3184084273",
  appId: "1:3184084273:web:8ad788cc24ad0bb21c9c10"
};

// Yahan apna admin email daalein:
const AUTHORIZED_ADMIN_EMAIL = "jagatjyotimohanty0@gmail.com";

// Initialize Firebase
firebase.initializeApp(firebaseConfig);
const auth = firebase.auth();
const db = firebase.firestore();