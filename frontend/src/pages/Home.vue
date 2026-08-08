<script setup>
import { useRouter } from "vue-router";

const router = useRouter();

function exploreTreks() {
  router.push("/treks");
}

function register() {
  router.push("/register");
}
</script>

<template>
  <div>
    <h1>Trekking Management Application</h1>

    <p>Explore trekking adventures and book your next trek.</p>

    <button @click="exploreTreks">Explore Treks</button>

    <button @click="register">Register</button>

    <hr />

    <h2>Discover Amazing Treks</h2>

    <p>
      Browse available trekking routes, check difficulty and duration, and find
      the perfect adventure for you.
    </p>

    <h2>Easy Booking</h2>

    <p>
      Create an account, choose a trek, and manage your bookings from your
      dashboard.
    </p>
  </div>
</template>
