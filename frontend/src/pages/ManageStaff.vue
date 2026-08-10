<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import "../assets/button.css";
const staffs = ref([]);

async function loadStaff() {
  try {
    const response = await axios.get("http://localhost:5000/api/admin/staff", {
      withCredentials: true,
    });

    staffs.value = response.data;
  } catch (error) {
    console.log(error);
  }
}
async function deleteStaff(staffId) {
  const ok = confirm("Are you sure you want to delete this staff?");

  if (!ok) {
    return;
  }

  try {
    await axios.delete(
      `http://localhost:5000/api/admin/delete-staff/${staffId}`,
      {
        withCredentials: true,
      },
    );

    await loadStaff();
  } catch (error) {
    console.log(error);
  }
}
onMounted(() => {
  loadStaff();
});
</script>

<template>
  <h1>Manage Staff</h1>
  <br />
  <router-link to="/admin/create-staff">
    <button class="create-button-staff">
      <span>
        <svg
          height="24"
          width="24"
          viewBox="0 0 24 24"
          xmlns="http://www.w3.org/2000/svg"
        >
          <path d="M0 0h24v24H0z" fill="none"></path>
          <path
            d="M11 11V5h2v6h6v2h-6v6h-2v-6H5v-2z"
            fill="currentColor"
          ></path>
        </svg>
        Create Staff
      </span>
    </button>
  </router-link>

  <br />

  <div v-for="staff in staffs" :key="staff.id">
    <div class="user-card">
      <h2>{{ staff.name }}</h2>
      <p>Email: {{ staff.email }}</p>
      <p>Contact: {{ staff.contact_number }}</p>
      <p>Experience: {{ staff.experience_years }}</p>
      <p>Specialization: {{ staff.specialization }}</p>
      <router-link :to="`/admin/update-staff/${staff.id}`">
        <button class="btz-edit">Edit</button>
      </router-link>
      <button class="btz-delete" @click="deleteStaff(staff.id)">Delete</button>
    </div>
  </div>
</template>
