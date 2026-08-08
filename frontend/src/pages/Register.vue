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
  <h1>Register</h1>
  <label>Name</label><br />
  <input v-model="name" />
  <br /><br />
  <label>Email</label><br />
  <input type="email" v-model="email" />
  <br /><br />
  <label>Password</label><br />
  <input type="password" v-model="password" />
  <br /><br />
  <button @click="register">Register</button>
</template>
