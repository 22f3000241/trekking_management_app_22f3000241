<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const users = ref([]);

async function loadUsers() {
  try {
    const response = await axios.get("http://localhost:5000/api/admin/users", {
      withCredentials: true,
    });

    users.value = response.data;
  } catch (error) {
    console.log(error);
  }
}

async function updateUser(userId, isActive, isBlacklisted) {
  try {
    const response = await axios.put(
      `http://localhost:5000/api/admin/update-user/${userId}`,
      {
        is_active: isActive,
        is_blacklisted: isBlacklisted,
      },
      {
        withCredentials: true,
      },
    );

    alert(response.data.message);

    await loadUsers();
  } catch (error) {
    console.log(error);

    alert(error.response?.data?.message || "Failed to update user");
  }
}

onMounted(() => {
  loadUsers();
});
</script>

<template>
  <h1>Manage Users</h1>

  <hr />

  <div v-for="user in users" :key="user.id">
    <h2>{{ user.name }}</h2>

    <p>Email: {{ user.email }}</p>

    <p>Contact: {{ user.contact_number }}</p>

    <p>Role: {{ user.role }}</p>

    <p>
      Status:
      {{ user.is_active ? "Active" : "Deactivated" }}
    </p>

    <p>
      Blacklist:
      {{ user.is_blacklisted ? "Blacklisted" : "Not Blacklisted" }}
    </p>

    <button @click="updateUser(user.id, !user.is_active, user.is_blacklisted)">
      {{ user.is_active ? "Deactivate" : "Activate" }}
    </button>

    <button @click="updateUser(user.id, user.is_active, !user.is_blacklisted)">
      {{ user.is_blacklisted ? "Unblacklist" : "Blacklist" }}
    </button>

    <button @click="$router.push(`/admin/users/edit/${user.id}`)">Edit</button>

    <hr />
  </div>
</template>
