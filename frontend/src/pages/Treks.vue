<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";

const treks = ref([]);

onMounted(async () => {
  try {
    const response = await axios.get("http://127.0.0.1:5000/api/treks");

    treks.value = response.data;

    console.log(response.data);
  } catch (error) {
    console.log(error);
  }
});
</script>

<template>
  <h1>Treks</h1>

  <div v-for="trek in treks" :key="trek.id">
    <h2>{{ trek.name }}</h2>

    <p>Location: {{ trek.location }}</p>

    <p>Difficulty: {{ trek.difficulty }}</p>

    <p>Duration: {{ trek.duration_days }} days</p>

    <hr />
  </div>
</template>
