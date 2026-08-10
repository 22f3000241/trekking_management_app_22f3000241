<script setup>
import { ref, onMounted, computed } from "vue";
import axios from "axios";
import "../assets/booking-history.css";
import "../assets/search-bar.css";
import "../assets/page-level.css";
import "../assets/button.css";
const treks = ref([]);
const bookings = ref([]);
const searchLocation = ref("");
const searchDifficulty = ref("");
const searchDuration = ref("");
const username = ref("");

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

async function loadProfile() {
  try {
    const response = await axios.get("http://localhost:5000/api/profile", {
      withCredentials: true,
    });

    username.value = response.data.name;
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
  loadProfile();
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
  <h1>Welcome, {{ username }}</h1>
  <br />
  <router-link to="/trekker/profile">
    <button class="create-button">Profile</button>
  </router-link>
  <hr />
  <h2>Available Treks</h2>
  <div class="trek-list">
    <div class="search-bar">
      <input v-model="searchLocation" placeholder="Search location" />
      <select v-model="searchDifficulty">
        <option value="">All Difficulties</option>
        <option value="Easy">Easy</option>
        <option value="Moderate">Moderate</option>
        <option value="Hard">Hard</option>
      </select>
      <input type="number" v-model="searchDuration" placeholder="Duration" />
    </div>
    <div v-for="trek in filteredTreks" :key="trek.id" class="trek-card">
      <div class="card-top">
        <h2>{{ trek.name }}</h2>
        <span class="difficulty">{{ trek.difficulty }}</span>
      </div>
      <p>Location: {{ trek.location }}</p>
      <p>Duration: {{ trek.duration_days }} days</p>
      <p>Available Slots: {{ trek.available_slots }}</p>
      <button class="book-btn" @click="bookTrek(trek.id)">Book Trek</button>
    </div>
  </div>
  <hr />
  <br />
  <h2>Booking History</h2>
  <br />

  <div class="booking-list">
    <button class="export-btn" @click="exportBookings">
      Export Booking History
    </button>

    <div
      v-for="booking in bookings"
      :key="booking.booking_id"
      class="booking-card"
    >
      <div class="card-top">
        <h2>{{ booking.trek_name }}</h2>
        <span class="status">{{ booking.status }}</span>
      </div>
      <p>Location: {{ booking.location }}</p>
      <p>Booking Date: {{ booking.booking_date }}</p>
      <button class="cancel-btn" @click="cancelBooking(booking.booking_id)">
        Cancel
      </button>
    </div>
  </div>
</template>
