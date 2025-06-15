import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import TemplatesView from '@/views/TemplatesView.vue'
import FormView from '@/views/FormView.vue'
import EditView from '@/views/EditView.vue'
import LoginView from '@/views/LoginView.vue'
import { useAuthStore } from '@/stores/auth'
import RegisterView from '@/views/RegisterView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'Home',
      component: HomeView,
    },
    {
      path: '/templates',
      name: 'Templates',
      // route level code-splitting
      // this generates a separate chunk (About.[hash].js) for this route
      // which is lazy-loaded when the route is visited.
      component: TemplatesView,
      meta : { requiresAuth: true},  // Example of a route that requires authentication
    },
    {
      path: '/form/:id',
      name: 'Form',
      component: FormView,
      props: true,
      meta : { requiresAuth: true},
    },
    {
      path: '/edit/:resume_id',
      name: 'Edit',
      component: EditView,
      props: true,
      meta : { requiresAuth: true},
    },
    {
      path: '/login',
      name: 'Login',
      component: LoginView,
      meta : { requiresAuth: false}, // Login page does not require authentication
    },
    {
      path: '/register',
      name: 'Register',
      component: RegisterView,
      meta : { requiresAuth: false}, // Login page does not require authentication
    },
  ],
})

router.beforeEach((to, from, next) => {
  const auth = useAuthStore();
  if(!auth.initialized){
    auth.initialize()
  }
  const isLoggedIn = !!auth.accessToken;
  if(to.meta.requiresAuth && !isLoggedIn) {
    return next({ name: 'Login' , query : {next : to.fullPath}}) // Redirect to home if not authenticated
  }
  if(
    isLoggedIn &&
    (to.name === "Login" || to.name === "Register" || to.name === "Home")
  ) {
    return next({ name: 'Templates' });
  }
  next();
})

export default router
