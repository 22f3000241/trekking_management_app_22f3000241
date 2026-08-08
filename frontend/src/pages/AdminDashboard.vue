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
    <h1>Admin Dashboard</h1>
    <hr />
    <p>Total Treks: {{ totalTreks }}</p>
    <p>Total Users: {{ totalUsers }}</p>
    <p>Total Staff: {{ totalStaff }}</p>
    <p>Total Bookings: {{ totalBookings }}</p>
    <hr />

    <router-link to="/admin/treks">
      <button>Manage Treks</button>
    </router-link>
    <br /><br />
    <router-link to="/admin/users">
      <button>Manage Users</button>
    </router-link>
    <br /><br />
    <router-link to="/admin/staff">
      <button>Manage Staff</button>
    </router-link>
    <br /><br />
    <button @click="logout">Logout</button>
  </div>
</template>
