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
  <h2>Login</h2>
  <p>Email</p>
  <input type="Email" v-model="email" />
  <p>Password</p>
  <input type="password" v-model="password" />
  <br /><br />
  <button @click="login">Login</button>
</template>
