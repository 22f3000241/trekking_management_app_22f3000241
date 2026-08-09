<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";

const router = useRouter();
const name = ref("");
const email = ref("");
const role = ref("");

onMounted(async () => {
  try {
    const response = await axios.get("http://localhost:5000/api/profile", {
      withCredentials: true,
    });

    name.value = response.data.name;
    email.value = response.data.email;
    role.value = response.data.role;
  } catch (error) {
    console.log(error);
  }
});

async function updateProfile() {
  if (!name.value || !email.value) {
    alert("Please fill all fields.");
    return;
  }

  try {
    const response = await axios.put(
      "http://localhost:5000/api/profile",
      { name: name.value, email: email.value },
      { withCredentials: true },
    );

    alert(response.data.message);

    router.push("/trekker");
  } catch (error) {
    console.log(error);
  }
}
</script>

<template>
  <div class="profile-card">
    <h1>My Profile</h1>

    <div class="field">
      <label>Name</label>
      <input v-model="name" />
    </div>
    <div class="field">
      <label>Email</label>
      <input v-model="email" />
    </div>

    <div class="field">
      <label>Role</label>
      <input v-model="role" disabled />
    </div>

    <button class="btn-tma-primary" @click="updateProfile">
      Update Profile
    </button>
  </div>
</template>
