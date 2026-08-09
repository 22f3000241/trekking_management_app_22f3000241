<script setup>
import { ref } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";

const router = useRouter();
const name = ref("");
const email = ref("");
const password = ref("");
const contactNumber = ref("");

async function createStaff() {
  if (!name.value || !email.value || !password.value || !contactNumber.value) {
    alert("Please fill all fields.");
    return;
  }

  try {
    const response = await axios.post(
      "http://localhost:5000/api/admin/create-staff",
      {
        name: name.value,
        email: email.value,
        password: password.value,
        contact_number: contactNumber.value,
      },
      {
        withCredentials: true,
      },
    );

    console.log(response.data);
    router.push("/admin/staff");
  } catch (error) {
    console.log(error);
  }
}
</script>

<template>
  <h1>Create Staff</h1>

  <label>Name</label><br />
  <input v-model="name" />
  <br /><br />
  <label>Email</label><br />
  <input v-model="email" />
  <br /><br />
  <label>Contact Number</label><br />
  <input v-model="contactNumber" />
  <br /><br />
  <label>Password</label><br />
  <input type="password" v-model="password" />
  <br /><br />
  <button @click="createStaff">Create Staff</button>
</template>
