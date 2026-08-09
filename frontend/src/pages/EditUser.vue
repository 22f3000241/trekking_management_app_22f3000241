<script setup>
import { ref, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";
import axios from "axios";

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
  <h1>Edit User</h1>

  <hr />

  <label>Name:</label>
  <br />

  <input v-model="name" type="text" />

  <br /><br />

  <label>Email:</label>
  <br />

  <input v-model="email" type="email" />

  <br /><br />

  <label>Contact Number:</label>
  <br />

  <input v-model="contactNumber" type="text" />

  <br /><br />

  <button @click="saveUser">Save Changes</button>

  <button @click="cancelEdit">Cancel</button>
</template>
