import { createRouter, createWebHistory } from "vue-router";

import Login from "../pages/Login.vue";
import Register from "../pages/Register.vue";
import Treks from "../pages/Treks.vue";
import AdminDashboard from "../pages/AdminDashboard.vue";
import TrekkerDashboard from "../pages/TrekkerDashboard.vue";
import StaffDashboard from "../pages/StaffDashboard.vue";

const router = createRouter({
  history: createWebHistory(),

  routes: [
    {
      path: "/login",
      component: Login,
    },
    {
      path: "/register",
      component: Register,
    },
    {
      path: "/treks",
      component: Treks,
    },
    {
      path: "/admin",
      component: AdminDashboard,
    },
    {
      TrekkerDashboard: "/trekker",
      component: TrekkerDashboard,
    },
    {
      StaffDashboard: "/staff",
      component: StaffDashboard,
    },
  ],
});

export default router;
