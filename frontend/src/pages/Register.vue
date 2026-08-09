<script setup>
import { ref } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";

const router = useRouter();
const name = ref("");
const email = ref("");
const password = ref("");

async function register() {
  if (!name.value || !email.value || !password.value) {
    alert("Please fill all fields.");
    return;
  }

  try {
    const response = await axios.post("http://localhost:5000/api/register", {
      name: name.value,
      email: email.value,
      password: password.value,
    });

    alert(response.data.message);

    router.push("/login");
  } catch (error) {
    console.log(error);

    if (error.response) {
      alert(error.response.data.message);
    }
  }
}
</script>

<template>
  <div class="content">
    <div class="form-side">
      <h1>Create an account</h1>
      <br />
      <p class="subtitle">Enter your details to create your account</p>
      <br />
      <form @submit.prevent="register">
        <label for="name">Name</label>
        <input id="name" type="text" v-model="name" />
        <label for="email">Email</label>
        <input id="email" type="email" v-model="email" />
        <label for="password">Password</label>
        <input id="password" type="password" v-model="password" />
        <button type="submit" class="sign-in-btn">Register</button>
      </form>
    </div>
  </div>
</template>

<style scoped>
form label {
  display: block;
  font-weight: 700;
  font-size: 0.85rem;
  color: #344767;
  margin-bottom: 6px;
}

form input[type="text"],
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

form button {
  width: 15%;
  padding: 5px 5px;
  font-size: 1.1rem;
  font-weight: 90;
}
</style>
