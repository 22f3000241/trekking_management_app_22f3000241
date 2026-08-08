<script setup>
import { ref, onMounted, computed } from "vue";
import axios from "axios";

const treks = ref([]);
const bookings = ref([]);
const searchLocation = ref("");
const searchDifficulty = ref("");
const searchDuration = ref("");

async function loadTreks() {
  try {
    const response = await axios.get("http://127.0.0.1:5000/api/treks", {
      withCredentials: true,
    });

    treks.value = response.data;
  } catch (error) {
    console.log(error);
  }
}

async function bookTrek(trekId) {
  try {
    const response = await axios.post(
      "http://localhost:5000/api/bookings",
      { trek_id: trekId },
      { withCredentials: true },
    );

    alert(response.data.message);

    await loadTreks();
    await loadBookings();
  } catch (error) {
    console.log(error);
  }
}

async function loadBookings() {
  try {
    const response = await axios.get("http://localhost:5000/api/bookings", {
      withCredentials: true,
    });

    bookings.value = response.data;
  } catch (error) {
    console.log(error);
  }
}

async function cancelBooking(bookingId) {
  try {
    const response = await axios.delete(
      `http://localhost:5000/api/bookings/${bookingId}`,
      { withCredentials: true },
    );

    alert(response.data.message);

    await loadTreks();
    await loadBookings();
  } catch (error) {
    console.log(error);
  }
}

const filteredTreks = computed(() => {
  return treks.value.filter((trek) => {
    const locationMatch = trek.location
      .toLowerCase()
      .includes(searchLocation.value.toLowerCase());

    const difficultyMatch =
      !searchDifficulty.value || trek.difficulty === searchDifficulty.value;

    const durationMatch =
      !searchDuration.value || trek.duration_days == searchDuration.value;

    return locationMatch && difficultyMatch && durationMatch;
  });
});

onMounted(() => {
  loadTreks();
  loadBookings();
});

async function exportBookings() {
  try {
    const response = await axios.post(
      "http://localhost:5000/api/bookings/export",
      {},
      { withCredentials: true },
    );
    const taskId = response.data.task_id;
    alert("Export started. Please wait!");
    checkExportStatus(taskId);
  } catch (error) {
    console.log(error);
  }
}

async function checkExportStatus(taskId) {
  try {
    const response = await axios.get(
      `http://localhost:5000/api/bookings/export/${taskId}`,
      { withCredentials: true },
    );
    if (response.data.status === "processing") {
      setTimeout(() => checkExportStatus(taskId), 1000);
      return;
    }
    if (response.data.status === "completed") {
      window.location.href = `http://localhost:5000/exports/${response.data.filename}`;
    }
  } catch (error) {
    console.log(error);
  }
}
</script>

<template>
  <h1>Trekker Dashboard</h1>
  <router-link to="/trekker/profile">
    <button>Profile</button>
  </router-link>

  <hr />
  <h1>Available Treks</h1>

  <input v-model="searchLocation" placeholder="Search location" />

  <select v-model="searchDifficulty">
    <option value="">All Difficulties</option>
    <option value="Easy">Easy</option>
    <option value="Moderate">Moderate</option>
    <option value="Hard">Hard</option>
  </select>

  <input type="number" v-model="searchDuration" placeholder="Duration" />

  <hr />

  <div v-for="trek in filteredTreks" :key="trek.id">
    <h2>{{ trek.name }}</h2>
    <p>Location: {{ trek.location }}</p>
    <p>Difficulty: {{ trek.difficulty }}</p>
    <p>Duration: {{ trek.duration_days }}</p>
    <p>Available Slots: {{ trek.available_slots }}</p>

    <button @click="bookTrek(trek.id)">Book Trek</button>

    <hr />
  </div>

  <h1>Booking History</h1>
  <button @click="exportBookings">Export Booking History</button>

  <hr />

  <hr />

  <div v-for="booking in bookings" :key="booking.booking_id">
    <h2>{{ booking.trek_name }}</h2>
    <p>Location: {{ booking.location }}</p>
    <p>Booking Date: {{ booking.booking_date }}</p>
    <p>Status: {{ booking.status }}</p>

    <button @click="cancelBooking(booking.booking_id)">Cancel</button>

    <hr />
  </div>
</template>
