<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const treks = ref([]);
const bookings = ref([]);

async function loadTreks() {
  try {
    const response = await axios.get("http://localhost:5000/api/treks", {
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
  const ok = confirm("Are you sure you want to cancel this booking?");

  if (!ok) {
    return;
  }
  try {
    const response = await axios.delete(
      `http://localhost:5000/api/bookings/${bookingId}`,
      {
        withCredentials: true,
      },
    );

    alert(response.data.message);

    await loadTreks();
    await loadBookings();
  } catch (error) {
    console.log(error);
  }
}

onMounted(() => {
  loadTreks();
  loadBookings();
});
</script>

<template>
  <h1>Available Treks</h1>

  <hr />

  <div v-for="trek in treks" :key="trek.id">
    <h2>{{ trek.name }}</h2>
    <p>Location: {{ trek.location }}</p>
    <p>Difficulty: {{ trek.difficulty }}</p>
    <p>Duration : {{ trek.duration_days }}</p>
    <p>Available Slots : {{ trek.available_slots }}</p>
    <button @click="bookTrek(trek.id)">Book Trek</button>
    <hr />
  </div>

  <h1>Booking History</h1>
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
