<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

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
  <h1>Assigned Treks</h1>

  <hr />
  <div v-for="trek in treks" :key="trek.id">
    <h2>{{ trek.name }}</h2>
    <p>Location: {{ trek.location }}</p>
    <p>Status: {{ trek.status }}</p>
    <p>Available Slots: {{ trek.available_slots }}</p>
    <router-link :to="`/staff/participants/${trek.id}`">
      <button>Participants</button>
    </router-link>
    <router-link :to="`/staff/update-trek/${trek.id}`">
      <button>Update</button>
    </router-link>
    <hr />
  </div>
</template>
