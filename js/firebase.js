// Firebase init shared across all pages
import { initializeApp } from "https://www.gstatic.com/firebasejs/12.12.1/firebase-app.js";
import {
  getAuth,
  onAuthStateChanged,
  GoogleAuthProvider,
  signInWithPopup,
  signInWithRedirect,
  getRedirectResult,
  signOut
} from "https://www.gstatic.com/firebasejs/12.12.1/firebase-auth.js";
import {
  getFirestore,
  doc,
  getDoc,
  setDoc,
  updateDoc,
  addDoc,
  collection,
  query,
  where,
  orderBy,
  getDocs,
  serverTimestamp,
  arrayUnion,
  deleteDoc,
  limit
} from "https://www.gstatic.com/firebasejs/12.12.1/firebase-firestore.js";

const firebaseConfig = {
  apiKey: "AIzaSyAoNhZ05y4H-xloa9_EcZGHW2brV6rW7-Y",
  authDomain: "retail-learning-marketplace.firebaseapp.com",
  projectId: "retail-learning-marketplace",
  storageBucket: "retail-learning-marketplace.firebasestorage.app",
  messagingSenderId: "473217143197",
  appId: "1:473217143197:web:e4264658ad18a530ec1f74",
  measurementId: "G-PK528W51XZ"
};

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);

const googleProvider = new GoogleAuthProvider();
googleProvider.setCustomParameters({ prompt: 'select_account' });

export {
  app, auth, db,
  onAuthStateChanged,
  GoogleAuthProvider, googleProvider,
  signInWithPopup, signInWithRedirect, getRedirectResult,
  signOut,
  doc, getDoc, setDoc, updateDoc, addDoc, collection,
  query, where, orderBy, getDocs, serverTimestamp, arrayUnion, deleteDoc, limit
};
