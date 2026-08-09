<template>
  <nav class="navbar">
    <div class="nav-links">
      <router-link to="/" class="nav-box">Home</router-link>
      <router-link to="/treks" class="nav-box">Treks</router-link>
      <router-link to="/login" class="nav-box">Login</router-link>
      <router-link to="/register" class="nav-box">Register</router-link>
    </div>
  </nav>
</template>

<style scoped>
.navbar {
  display: flex;
  gap: 12px;
  padding: 16px;
  background-color: #f5f5f5;
}

.nav-box {
  padding: 10px 20px;
  background-color: #ffffff;
  border: 1px solid #ddd;
  border-radius: 6px;
  text-decoration: none;
  color: #333;
  font-weight: 500;
  transition: all 0.2s ease;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.nav-box:hover {
  background-color: #609b60;
  color: #ffffff;
  border-color: #609b60;
  box-shadow: 0 2px 6px rgba(0, 123, 255, 0.3);
}

/* highlight the active route */
.nav-box.router-link-active {
  background-color: #609b60;
  color: #ffffff;
  border-color: #3f4041;
}
</style>
