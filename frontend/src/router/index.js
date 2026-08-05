import { createRouter, createWebHistory } from "vue-router";

import Login from "../pages/Login.vue";
import Register from "../pages/Register.vue";
import Treks from "../pages/Treks.vue";
import AdminDashboard from "../pages/AdminDashboard.vue";
import TrekkerDashboard from "../pages/TrekkerDashboard.vue";
import StaffDashboard from "../pages/StaffDashboard.vue";
import AdminTreks from "../pages/AdminTreks.vue";
import Home from "../pages/Home.vue";
import CreateTrek from "../pages/CreateTrek.vue";

const router = createRouter({
  history: createWebHistory(),

  routes: [
    {
      path: "/",
      component: Home,
    },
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
      path: "/trekker",
      component: TrekkerDashboard,
    },
    {
      path: "/staff",
      component: StaffDashboard,
    },
    {
      path: "/admin/treks",
      component: AdminTreks,
    },
    {
      path: "/admin/create-trek",
      component: CreateTrek,
    },
  ],
});

export default router;
