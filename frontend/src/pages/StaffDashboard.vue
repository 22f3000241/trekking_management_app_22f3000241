<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import "../assets/instructor-page.css";
const treks = ref([]);
const participants = ref([]);

async function loadTreks() {
  try {
    const response = await axios.get("http://localhost:5000/api/staff/treks", {
      withCredentials: true,
    });
    treks.value = response.data;
  } catch (error) {
    console.log(error);
  }
}
async function loadParticipants(trekId) {
  try {
    const response = await axios.get(
      `http://localhost:5000/api/staff/treks/${trekId}`,
      {
        withCredentials: true,
      },
    );

    participants.value = response.data;
  } catch (error) {
    console.log(error);
  }
}
onMounted(() => {
  loadTreks();
});
</script>
<template>
  <div class="instructor-page">
    <h1>Staff Dashboard</h1>
    <hr />
    <div v-for="trek in treks" :key="trek.id">
      <div class="user-card">
        <h2>{{ trek.name }}</h2>
        <p>Location: {{ trek.location }}</p>
        <p>Status: {{ trek.status }}</p>
        <p>Available Slots: {{ trek.available_slots }}</p>
        <div class="actions">
          <router-link :to="`/staff/participants/${trek.id}`">
            <button class="btn-marquee">Participants</button>
          </router-link>
          <router-link :to="`/staff/update-trek/${trek.id}`">
            <button class="update-btn">Update</button>
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>
