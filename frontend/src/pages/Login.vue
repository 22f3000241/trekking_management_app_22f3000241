<script setup>
import axios from "axios";
import { ref } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

const email = ref("");

const password = ref("");
async function login() {
  try {
    const response = await axios.post(
      "http://localhost:5000/api/login",
      { email: email.value, password: password.value },
      { withCredentials: true },
    );
    console.log(response.data);
    if (response.data.role === "admin") {
      router.push("/admin");
    } else if (response.data.role === "staff") {
      router.push("/staff");
    } else {
      router.push("/trekker");
    }
  } catch (error) {
    console.log(error);
    if (error.response) {
      console.log(error.response.data);
      console.log(error.response.status);
    }
  }
}
</script>

<template>
  <div class="content">
    <div class="form-side">
      <h1>Welcome back</h1>
      <br />
      <p class="subtitle">Enter your email and password to Login</p>
      <br />

      <form @submit.prevent="login">
        <label for="email">Email</label>
        <input id="email" type="email" v-model="email" />

        <label for="password">Password</label>
        <input id="password" type="password" v-model="password" />

        <button type="submit" class="sign-in-btn">Login</button>
      </form>
    </div>
  </div>
</template>

<style scoped>
* {
  box-sizing: border-box;
}

.page {
  min-height: 100vh;
  background: #ffffff;
  font-family:
    -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
  color: #344767;
}
form label {
  display: block;
  font-weight: 700;
  font-size: 0.85rem;
  color: #344767;
  margin-bottom: 6px;
}

form input[type="email"],
form input[type="password"] {
  width: 100%;
  padding: 15px 15px;
  margin-bottom: 22px;
  border: 1px solid #d2d6da;
  border-radius: 10px;
  font-size: 0.95rem;
  color: #344767;
  outline: none;
  transition:
    border-color 0.2s ease,
    box-shadow 0.2s ease;
}

form input[type="email"]:focus,
form input[type="password"]:focus {
  border-color: #7cd334;
  box-shadow: 0 0 0 3px rgba(124, 211, 52, 0.15);
}

form button {
  width: 15%;
  padding: 5px 5px;
  font-size: 1.1rem;
  font-weight: 90;
}
</style>
