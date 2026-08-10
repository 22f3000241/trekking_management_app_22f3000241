<script setup>
import { ref } from "vue";
import axios from "axios";
import { useRouter } from "vue-router";
import "../assets/create-trek.css";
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
  <div class="create-trek">
    <h1>Create Trek</h1>

    <div class="label">
      <label>Name</label>
      <input v-model="name" />
    </div>

    <div class="label">
      <label>Location</label>
      <input v-model="location" />
    </div>

    <div class="label">
      <label>Difficulty</label>
      <select v-model="difficulty">
        <option value="Easy">Easy</option>
        <option value="Moderate">Moderate</option>
        <option value="Hard">Hard</option>
      </select>
    </div>

    <div class="label">
      <label>Duration</label>
      <input type="number" v-model="durationDays" />
    </div>

    <div class="label">
      <label>Total Slots</label>
      <input type="number" v-model="totalSlots" />
    </div>

    <div class="label">
      <label>Start Date</label>
      <input type="date" v-model="startDate" />
    </div>

    <div class="label">
      <label>End Date</label>
      <input type="date" v-model="endDate" />
    </div>

    <div class="label">
      <label>Assigned Staff</label>
      <input type="number" v-model="assignedStaffId" />
    </div>

    <div class="btn">
      <button @click="createTrek">Create Trek</button>
    </div>
  </div>
</template>
