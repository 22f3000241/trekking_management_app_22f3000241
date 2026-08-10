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
import UpdateTrek from "../pages/UpdateTrek.vue";
import Participants from "../pages/Participants.vue";
import UpdateStaffTrek from "../pages/UpdateStaffTrek.vue";
import ManageStaff from "../pages/ManageStaff.vue";
import CreateStaff from "../pages/CreateStaff.vue";
import UpdateStaff from "../pages/UpdateStaff.vue";
import ManageUsers from "../pages/ManageUsers.vue";
import Profile from "../pages/Profile.vue";
import EditUser from "../pages/EditUser.vue";
const router = createRouter({
  history: createWebHistory(),

  routes: [
    {
      path: "/",
      component: Home,
      meta: { showNavbar: true },
    },

    {
      path: "/login",
      component: Login,
      meta: { showNavbar: true },
    },

    {
      path: "/register",
      component: Register,
      meta: { showNavbar: true },
    },
    {
      path: "/treks",
      component: Treks,
      meta: { showNavbar: true },
    },
    {
      path: "/admin",
      component: AdminDashboard,
      meta: { showNavbar: false },
    },
    {
      path: "/trekker",
      component: TrekkerDashboard,
      meta: { showNavbar: false },
    },
    {
      path: "/staff",
      component: StaffDashboard,
      meta: { showNavbar: true },
    },
    {
      path: "/admin/treks",
      component: AdminTreks,
      meta: { showNavbar: false },
    },
    {
      path: "/admin/create-trek",
      component: CreateTrek,
      meta: { showNavbar: false },
    },
    {
      path: "/admin/update-trek/:id",
      component: UpdateTrek,
      meta: { showNavbar: false },
    },
    {
      path: "/staff/participants/:id",
      component: Participants,
      meta: { showNavbar: false },
    },
    {
      path: "/staff/update-trek/:id",
      component: UpdateStaffTrek,
      meta: { showNavbar: false },
    },
    {
      path: "/admin/staff",
      component: ManageStaff,
      meta: { showNavbar: false },
    },
    {
      path: "/admin/create-staff",
      component: CreateStaff,
      meta: { showNavbar: false },
    },
    {
      path: "/admin/update-staff/:id",
      component: UpdateStaff,
      meta: { showNavbar: false },
    },

    {
      path: "/admin/users",
      component: ManageUsers,
      meta: { showNavbar: false },
    },
    {
      path: "/trekker/profile",
      component: Profile,
      meta: { showNavbar: false },
    },
    {
      path: "/admin/users/edit/:id",
      component: EditUser,
      meta: { showNavbar: false },
    },
  ],
});

export default router;
