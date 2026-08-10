<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import { useRoute, useRouter } from "vue-router";
import "../assets/staff-update.css";
const route = useRoute();
const router = useRouter();

const staffId = route.params.id;

const name = ref("");
const email = ref("");
const contactNumber = ref("");
const experienceYears = ref("");
const specialization = ref("");
const isActive = ref(false);
const isBlacklisted = ref(false);

onMounted(async () => {
  try {
    const response = await axios.get(
      `http://localhost:5000/api/admin/staff/${staffId}`,
      { withCredentials: true },
    );

    name.value = response.data.name;
    email.value = response.data.email;
    contactNumber.value = response.data.contact_number;
    experienceYears.value = response.data.experience_years;
    specialization.value = response.data.specialization;
    isActive.value = response.data.is_active;
    isBlacklisted.value = response.data.is_blacklisted;
  } catch (error) {
    console.log(error);
  }
});

async function updateStaff() {
  if (!name.value || !email.value || !contactNumber.value) {
    alert("Please fill all required fields.");
    return;
  }

  try {
    const response = await axios.put(
      `http://localhost:5000/api/admin/update-staff/${staffId}`,
      {
        name: name.value,
        email: email.value,
        contact_number: contactNumber.value,
        experience_years: Number(experienceYears.value),
        specialization: specialization.value,
        is_active: isActive.value,
        is_blacklisted: isBlacklisted.value,
      },
      { withCredentials: true },
    );

    alert(response.data.message);

    router.push("/admin/staff");
  } catch (error) {
    console.log(error);
  }
}
</script>

<template>
  <h1>Update Staff</h1>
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
      <input type="number" v-model="contactNumber" />
    </div>

    <div class="form-group">
      <label class="user-info">Experience</label><br />
      <input type="number" v-model="experienceYears" />
    </div>

    <div class="form-group">
      <label class="user-info">Specialization</label><br />
      <input type="text" v-model="specialization" />
    </div>

    <div class="checkbox-group">
      <label class="user-info">Active</label>
      <input type="checkbox" v-model="isActive" />
    </div>
    <div class="checkbox-group">
      <label class="user-info">Blacklisted</label>
      <input type="checkbox" v-model="isBlacklisted" />
    </div>

    <button class="update-btn" @click="updateStaff">Update Staff</button>
  </div>
</template>
