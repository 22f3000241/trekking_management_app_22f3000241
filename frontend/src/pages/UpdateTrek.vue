<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import { useRouter, useRoute } from "vue-router";

import "../assets/update-trek.css";

const router = useRouter();
const route = useRoute();

const trekId = route.params.id;
const name = ref("");
const location = ref("");
const difficulty = ref("");
const durationDays = ref("");
const totalSlots = ref("");
const startDate = ref("");
const endDate = ref("");
const assignedStaffId = ref("");

onMounted(async () => {
  try {
    const response = await axios.get(
      `http://localhost:5000/api/admin/treks/${trekId}`,
      {
        withCredentials: true,
      },
    );

    name.value = response.data.name;
    location.value = response.data.location;
    difficulty.value = response.data.difficulty;
    durationDays.value = response.data.duration_days;
    totalSlots.value = response.data.total_slots;
    startDate.value = response.data.start_date;
    endDate.value = response.data.end_date;
    assignedStaffId.value = response.data.assigned_staff_id;
  } catch (error) {
    console.log(error);
  }
});

async function updateTrek() {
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
    const response = await axios.put(
      `http://localhost:5000/api/admin/update-trek/${trekId}`,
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

    alert(response.data.message);

    router.push("/admin/treks");
  } catch (error) {
    console.log(error);
  }
}
</script>

<template>
  <form>
    <div class="update-trek">
      <h1>Update Trek</h1>
      <div class="label">
        <label>Name</label><br />
        <input v-model="name" />
      </div>

      <div class="label">
        <label>Location</label><br />
        <input v-model="location" />
      </div>

      <div class="label">
        <label>Difficulty</label><br />
        <select v-model="difficulty">
          <option value="Easy">Easy</option>
          <option value="Moderate">Moderate</option>
          <option value="Hard">Hard</option>
        </select>
      </div>

      <div class="label">
        <label>Duration</label><br />
        <input type="number" v-model="durationDays" />
      </div>

      <div class="label">
        <label>Total Slots</label><br />
        <input type="number" v-model="totalSlots" />
      </div>

      <div class="label">
        <label>Start Date</label><br />
        <input type="date" v-model="startDate" />
      </div>

      <div class="label">
        <label>End Date</label><br />
        <input type="date" v-model="endDate" />
      </div>

      <div class="label">
        <label>Assigned Staff</label><br />
        <input type="number" v-model="assignedStaffId" />
      </div>

      <div class="btn">
        <button @click="updateTrek">Update Trek</button>
      </div>
    </div>
  </form>
</template>
