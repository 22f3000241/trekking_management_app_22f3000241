<script setup>
import { useRouter } from "vue-router";

import "../assets/home-buttons.css";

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
    <p>Explore trekking adventures and book your next trek.</p>

    <br />

    <button class="btn-marquee" @click="exploreTreks">
      <span aria-hidden="true" class="marquee">Explore</span>
      <span class="text">Explore</span>
    </button>
    <button class="btn-marquee" @click="register">
      <span aria-hidden="true" class="marquee">Register</span>
      <span class="text">Register</span>
    </button>

    <br /><br />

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
