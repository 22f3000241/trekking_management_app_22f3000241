<script setup>
import { ref, onMounted } from "vue";
import axios from "axios";
import "../assets/manage-treks.css";
const treks = ref([]);

async function loadTreks() {
  try {
    const response = await axios.get("http://localhost:5000/api/admin/treks", {
      withCredentials: true,
    });

    treks.value = response.data;
  } catch (error) {
    console.log(error);
  }
}

async function deleteTreks(trekId) {
  const ok = confirm("Are you sure you want to delete this trek?");

  if (!ok) {
    return;
  }

  try {
    await axios.delete(
      `http://localhost:5000/api/admin/delete-trek/${trekId}`,
      {
        withCredentials: true,
      },
    );

    await loadTreks();
  } catch (error) {
    console.log(error);
  }
}

async function updateTreks(trekId) {
  try {
    await axios.put(`http://localhost:5000/api/admin/update-trek/${trekId}`, {
      withCredentials: true,
    });

    await loadTreks();
  } catch (error) {
    console.log(error);
  }
}

async function createTrek() {
  try {
    await axios.post("http://localhost:5000/api/admin/create-trek", {
      withCredentials: true,
    });

    await loadTreks();
  } catch (error) {
    console.log(error);
  }
}

onMounted(() => {
  loadTreks();
});
</script>

<template>
  <h1>Manage Treks</h1>
  <br />
  <router-link to="/admin/create-trek">
    <button class="create-button1">
      <span>
        <svg
          height="24"
          width="24"
          viewBox="0 0 24 24"
          xmlns="http://www.w3.org/2000/svg"
        >
          <path d="M0 0h24v24H0z" fill="none"></path>
          <path
            d="M11 11V5h2v6h6v2h-6v6h-2v-6H5v-2z"
            fill="currentColor"
          ></path>
        </svg>
        Create Trek
      </span>
    </button>
  </router-link>
  <br /><br /><br />

  <div class="treks-container">
    <div v-for="trek in treks" :key="trek.id">
      <div class="trek-card">
        <h2>{{ trek.name }}</h2>

        <p>Location : {{ trek.location }}</p>
        <p>Difficulty : {{ trek.difficulty }}</p>
        <p>Status : {{ trek.status }}</p>
        <div class="card-buttons">
          <div class="btz">
            <router-link :to="`/admin/update-trek/${trek.id}`">
              <button>EDIT</button>
            </router-link>
          </div>
          <div class="btz">
            <button @click="deleteTreks(trek.id)">Delete</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
