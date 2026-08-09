<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";
const router = useRouter();
const totalTreks = ref(0);
const totalUsers = ref(0);
const totalStaff = ref(0);
const totalBookings = ref(0);

async function loadDashboard() {
  try {
    const response = await axios.get(
      "http://localhost:5000/api/admin/dashboard",
      {
        withCredentials: true,
      },
    );
    totalTreks.value = response.data.total_treks;
    totalStaff.value = response.data.total_staff;
    totalUsers.value = response.data.total_users;
    totalBookings.value = response.data.total_bookings;
  } catch (error) {
    console.log(error);
  }
}
async function logout() {
  try {
    await axios.post(
      "http://localhost:5000/api/logout",
      {},
      { withCredentials: true },
    );
    router.push("/login");
  } catch (error) {
    console.log(error);
  }
}
onMounted(() => {
  loadDashboard();
});
</script>

<template>
  <div class="dashboard-container">
    <div class="dashboard-header">
      <h1>Admin Dashboard</h1>
    </div>
    <br />

    <div class="stats-grid">
      <div class="stat-card">
        <span class="stat-label">Total Treks</span>
        <strong>{{ totalTreks }}</strong>
        <medium>Available destinations</medium>
      </div>

      <div class="stat-card">
        <span class="stat-label">Total Users</span>
        <strong>{{ totalUsers }}</strong>
        <medium>Registered trekkers</medium>
      </div>
      <div class="stat-card">
        <span class="stat-label">Total Staff</span>
        <strong>{{ totalStaff }}</strong>
        <medium>Management staff</medium>
      </div>

      <div class="stat-card">
        <span class="stat-label">Total Bookings</span>
        <strong>{{ totalBookings }}</strong>
        <medium>Trek reservations</medium>
      </div>
    </div>
    <div class="dashboard-divider"></div>
    <br />

    <router-link to="/admin/treks">
      <button class="dashboard-button">Manage Treks</button>
    </router-link>
    <br /><br />
    <router-link to="/admin/users">
      <button class="dashboard-button">Manage Users</button>
    </router-link>
    <br /><br />
    <router-link to="/admin/staff">
      <button class="dashboard-button">Manage Staff</button>
    </router-link>
    <br /><br />
    <button class="dashboard-button" @click="logout">Logout</button>
  </div>
</template>
