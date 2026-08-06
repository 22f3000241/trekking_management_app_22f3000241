<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import { useRoute, useRouter } from "vue-router";
const route = useRoute();
const router = useRouter();

const trekId = route.params.id;
const status = ref("");
const availableSlots = ref("");

onMounted(async () => {
  try {
    const response = await axios.get("http://localhost:5000/api/staff/treks", {
      withCredentials: true,
    });

    const trek = response.data.find((t) => t.id == trekId);

    if (trek) {
      status.value = trek.status;
      availableSlots.value = trek.available_slots;
    }
  } catch (error) {
    console.log(error);
  }
});

async function updateTrek() {
  try {
    const response = await axios.put(
      `http://localhost:5000/api/staff/treks/${trekId}`,
      {
        status: status.value,
        available_slots: Number(availableSlots.value),
      },
      {
        withCredentials: true,
      },
    );

    alert(response.data.message);

    router.push("/staff");
  } catch (error) {
    console.log("Status:", error.response.status);
    console.log("Response:", error.response.data);
  }
}
</script>

<template>
  <h1>Update Trek</h1>
  <label>Status</label><br />
  <select v-model="status">
    <option value="OPEN">OPEN</option>
    <option value="CLOSED">CLOSED</option>
  </select>
  <br /><br />
  <label>Available Slots</label><br />
  <input type="number" v-model="availableSlots" />
  <br /><br />
  <button @click="updateTrek">Update</button>
</template>
