<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import "../assets/users-page.css";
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
  <div class="users-page">
    <h1>Manage Users</h1>

    <div class="users-grid">
      <div v-for="user in users" :key="user.id" class="user-card">
        <div class="user-header">
          <div>
            <h2>{{ user.name }}</h2>
            <span class="role">{{ user.role }}</span>
          </div>

          <span
            class="status-badge"
            :class="user.is_active ? 'active' : 'inactive'"
          >
            {{ user.is_active ? "Active" : "Deactivated" }}
          </span>
        </div>

        <div class="user-info">
          <p>
            <strong>Email</strong>
            {{ user.email }}
          </p>

          <p>
            <strong>Contact</strong>
            {{ user.contact_number }}
          </p>

          <p>
            <strong>Blacklist</strong>
            <span
              :class="user.is_blacklisted ? 'blacklisted' : 'not-blacklisted'"
            >
              {{ user.is_blacklisted ? "Blacklisted" : "Not Blacklisted" }}
            </span>
          </p>
        </div>

        <div class="user-actions">
          <button
            class="action-btn"
            @click="updateUser(user.id, !user.is_active, user.is_blacklisted)"
          >
            {{ user.is_active ? "Deactivate" : "Activate" }}
          </button>

          <button
            class="action-btn"
            @click="updateUser(user.id, user.is_active, !user.is_blacklisted)"
          >
            {{ user.is_blacklisted ? "Unblacklist" : "Blacklist" }}
          </button>

          <button
            class="edit-btn"
            @click="$router.push(`/admin/users/edit/${user.id}`)"
          >
            Edit
          </button>
        </div>
      </div>
    </div>
  </div>
</template>
