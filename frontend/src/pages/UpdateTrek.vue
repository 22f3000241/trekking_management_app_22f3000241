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
const staff = ref([]);
onMounted(async () => {
  try {
    const trekResponse = await axios.get(
      `http://localhost:5000/api/admin/treks/${trekId}`,
      {
        withCredentials: true,
      },
    );

    name.value = trekResponse.data.name;
    location.value = trekResponse.data.location;
    difficulty.value = trekResponse.data.difficulty;
    durationDays.value = trekResponse.data.duration_days;
    totalSlots.value = trekResponse.data.total_slots;
    startDate.value = trekResponse.data.start_date;
    endDate.value = trekResponse.data.end_date;
    assignedStaffId.value = trekResponse.data.assigned_staff_id;

    const staffResponse = await axios.get(
      "http://localhost:5000/api/admin/staff",
      {
        withCredentials: true,
      },
    );

    staff.value = staffResponse.data;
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
  <div class="update-trek">
    <h1>Update Trek</h1>
    <div class="label">
      <label>Name</label><br />
      <input v-model="name" />
    </div>
    <br /><br />

    <div class="label">
      <label>Location</label><br />
      <input v-model="location" />
    </div>
    <br /><br />

    <div class="label">
      <label>Difficulty</label><br />
      <select v-model="difficulty">
        <option value="Easy">Easy</option>
        <option value="Moderate">Moderate</option>
        <option value="Hard">Hard</option>
      </select>
    </div>
    <br /><br />

    <div class="label">
      <label>Duration</label><br />
      <input type="number" v-model="durationDays" />
    </div>
    <br /><br />

    <div class="label">
      <label>Total Slots</label><br />
      <input type="number" v-model="totalSlots" />
    </div>
    <br /><br />

    <div class="label">
      <label>Start Date</label><br />
      <input type="date" v-model="startDate" />
    </div>
    <br /><br />

    <div class="label">
      <label>End Date</label><br />
      <input type="date" v-model="endDate" />
    </div>
    <br /><br />

    <div class="label">
      <label>Assigned Staff</label><br />

      <select v-model="assignedStaffId">
        <option value="">Select Staff</option>

        <option v-for="person in staff" :key="person.id" :value="person.id">
          ID:{{ person.id }} - {{ person.name }}
        </option>
      </select>
    </div>

    <div class="btn">
      <button @click="updateTrek">Update Trek</button>
    </div>
  </div>
</template>
