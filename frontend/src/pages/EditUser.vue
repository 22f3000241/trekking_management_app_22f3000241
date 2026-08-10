<script setup>
import { ref, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import axios from "axios";
import "../assets/edit-user.css";
const route = useRoute();
const router = useRouter();

const name = ref("");
const email = ref("");
const contactNumber = ref("");

async function loadUser() {
  try {
    const response = await axios.get(
      `http://localhost:5000/api/admin/users/${route.params.id}`,
      {
        withCredentials: true,
      },
    );

    name.value = response.data.name;
    email.value = response.data.email;
    contactNumber.value = response.data.contact_number || "";
  } catch (error) {
    console.log(error);

    alert(error.response?.data?.message || "Failed to load user");
  }
}

async function saveUser() {
  try {
    const response = await axios.put(
      `http://localhost:5000/api/admin/update-user/${route.params.id}`,
      {
        name: name.value,
        email: email.value,
        contact_number: contactNumber.value,
      },
      {
        withCredentials: true,
      },
    );

    alert(response.data.message);

    router.push("/admin/users");
  } catch (error) {
    console.log(error);

    alert(error.response?.data?.message || "Failed to update user");
  }
}

function cancelEdit() {
  router.push("/admin/users");
}

onMounted(() => {
  loadUser();
});
</script>

<template>
  <div class="user-card">
    <div class="edit-user">
      <h1>Edit User</h1>
    </div>

    <div class="edit-user">
      <label>Name:</label>
      <input v-model="name" type="text" />
    </div>

    <br /><br />
    <div class="edit-user">
      <label>Email:</label>
      <input v-model="email" type="email" />
    </div>
    <br />

    <div class="edit-user">
      <label>Contact Number:</label>
      <input v-model="contactNumber" type="text" />
    </div>
    <br /><br />

    <button class="btn-save" @click="saveUser">Save Changes</button>

    <button class="btn-cancel" @click="cancelEdit">Cancel</button>
  </div>
</template>
