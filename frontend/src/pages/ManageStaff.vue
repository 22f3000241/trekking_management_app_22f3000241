<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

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

  <router-link to="/admin/create-staff">
    <button>Create Staff</button>
  </router-link>

  <hr />

  <hr />

  <div v-for="staff in staffs" :key="staff.id">
    <h2>{{ staff.name }}</h2>
    <p>Email: {{ staff.email }}</p>
    <p>Contact: {{ staff.contact_number }}</p>
    <p>Experience: {{ staff.experience_years }}</p>
    <p>Specialization: {{ staff.specialization }}</p>
    <router-link :to="`/admin/update-staff/${staff.id}`">
      <button>Edit</button>
    </router-link>
    <button @click="deleteStaff(staff.id)">Delete</button>

    <hr />
  </div>
</template>
