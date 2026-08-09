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
    {
      path: "/admin/update-trek/:id",
      component: UpdateTrek,
    },
    {
      path: "/staff/participants/:id",
      component: Participants,
    },
    {
      path: "/staff/update-trek/:id",
      component: UpdateStaffTrek,
    },
    {
      path: "/admin/staff",
      component: ManageStaff,
    },
    {
      path: "/admin/create-staff",
      component: CreateStaff,
    },
    {
      path: "/admin/update-staff/:id",
      component: UpdateStaff,
    },

    {
      path: "/admin/users",
      component: ManageUsers,
    },
    {
      path: "/trekker/profile",
      component: Profile,
    },
    {
      path: "/admin/users/edit/:id",
      component: EditUser,
    },
  ],
});

export default router;
