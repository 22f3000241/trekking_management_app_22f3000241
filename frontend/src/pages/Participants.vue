<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import { useRoute } from "vue-router";
import "../assets/participants-page.css";

const route = useRoute();
const trekId = route.params.id;
const participants = ref([]);

async function loadParticipants() {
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
  loadParticipants();
});
</script>

<template>
  <div class="participants-page">
    <h1>Participants</h1>
    <hr />
    <div
      v-for="participant in participants"
      :key="participant.booking_id"
      class="participant-card"
    >
      <h2>{{ participant.trekker_name }}</h2>
      <p>Email: {{ participant.email }}</p>
      <p>Booking Date: {{ participant.booking_date }}</p>
      <p>Status: {{ participant.status }}</p>
      <hr />
    </div>
  </div>
</template>
