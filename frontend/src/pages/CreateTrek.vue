<script setup>
import { ref } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";

const router = useRouter();

const name = ref("");
const location = ref("");
const difficulty = ref("");
const durationDays = ref("");
const totalSlots = ref("");
const startDate = ref("");
const endDate = ref("");
const assignedStaffId = ref("");

async function createTrek() {
  if (
    !name.value ||
    !location.value ||
    !difficulty.value ||
    !durationDays.value ||
    !totalSlots.value ||
    !startDate.value ||
    !endDate.value ||
    !assignedStaffId.value
  ) {
    alert("Please fill all fields.");
    return;
  }
  try {
    const response = await axios.post(
      "http://localhost:5000/api/admin/create-trek",
      {
        name: name.value,
        location: location.value,
        difficulty: difficulty.value,
        duration_days: durationDays.value,
        total_slots: totalSlots.value,
        start_date: startDate.value,
        end_date: endDate.value,
        assigned_staff_id: assignedStaffId.value,
      },
      {
        withCredentials: true,
      },
    );

    console.log(response.data);

    router.push("/admin/treks");
  } catch (error) {
    console.log(error);
  }
}
</script>

<template>
  <h1>Create Trek</h1>

  <label>Name</label><br />
  <input v-model="name" />
  <br /><br />

  <label>Location</label><br />
  <input v-model="location" />
  <br /><br />

  <label>Difficulty</label><br />
  <select v-model="difficulty">
    <option value="Easy">Easy</option>
    <option value="Moderate">Moderate</option>
    <option value="Hard">Hard</option>
  </select>
  <br /><br />

  <label>Duration</label><br />
  <input type="number" v-model="durationDays" />
  <br /><br />

  <label>Total Slots</label><br />
  <input type="number" v-model="totalSlots" />
  <br /><br />

  <label>Start Date</label><br />
  <input type="date" v-model="startDate" />
  <br /><br />

  <label>End Date</label><br />
  <input type="date" v-model="endDate" />
  <br /><br />

  <label>Assigned Staff</label><br />
  <input type="number" v-model="assignedStaffId" />
  <br /><br />

  <button @click="createTrek">Create Trek</button>
</template>
