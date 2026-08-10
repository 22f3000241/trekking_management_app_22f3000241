<script setup>
import { ref } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";
import "../assets/create-staff.css";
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
  <div class="user-card">
    <div class="form-group">
      <label class="user-info">Name</label><br />
      <input type="text" v-model="name" />
    </div>
    <div class="form-group">
      <label class="user-info">Email</label><br />
      <input type="email" v-model="email" />
    </div>
    <div class="form-group">
      <label class="user-info">Contact Number</label><br />
      <input type="text" v-model="contactNumber" />
    </div>
    <div class="form-group">
      <label class="user-info">Password</label><br />
      <input type="password" v-model="password" />
    </div>
    <button class="create-button-staff" @click="createStaff">
      Create Staff
    </button>
  </div>
</template>
