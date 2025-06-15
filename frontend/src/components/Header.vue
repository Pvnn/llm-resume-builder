<script setup>
  import { RouterLink } from 'vue-router'
  import { useAuthStore } from '@/stores/auth';
  import { useRouter } from 'vue-router';
  import { computed } from 'vue';
  import { onMounted } from 'vue';
  const auth = useAuthStore();
  const isAuthenticated = computed(() => auth.isAuthenticated);
  const router = useRouter();
  const user = computed(() => auth.user);
  const logout = () => {
    auth.logout();
    router.push('/'); // Redirect to home after logout
  }
  onMounted(() => {
    if (auth.token && !auth.user) {
      auth.fetchUser(); // rehydrate user from token
    }
  });
</script>
<template>
  <header class="bg-white border-b border-gray-200 sticky top-0 z-50 backdrop-blur-sm bg-white/90 overflow-hidden">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between items-center h-20">
        <div class="flex items-center space-x-1">
          <div class="text-2xl font-bold text-gray-900 flex items-center">
            <!-- <span class="text-indigo-600 mr-1">LaTeX</span>Resume -->
            <img src="@/assets/logo.svg" alt="Logo" class="h-50 w-40 object-cover" />
            <span class="ml-2 text-xs px-2 py-1 bg-indigo-100 text-indigo-800 rounded-full uppercase tracking-wider font-semibold">Beta</span>
          </div>
        </div>
        <nav class="hidden md:flex items-center">
          <div class="flex space-x-1">
            <router-link to="/" class="px-4 py-2 text-gray-600 hover:text-gray-900 rounded-md hover:bg-gray-50 transition-colors">Home</router-link>
            <router-link to="/templates" class="px-4 py-2 text-gray-600 hover:text-gray-900 rounded-md hover:bg-gray-50 transition-colors">Templates</router-link>
          </div>
          <div v-if="isAuthenticated" class="ml-6 flex items-center border-l border-gray-200 pl-6 space-x-4">
            <button @click="logout" class="cursor-pointer text-gray-600 hover:text-gray-900 flex items-center px-4 py-2 rounded-md hover:bg-gray-50 transition-colors">
              Log out
            </button>
            <span v-if="user.name" class="text-gray-600 hover:text-gray-900 flex items-center px-4 py-2 rounded-md">Hello, {{user.name}}</span>
          </div>
          <div v-else class="ml-6 flex items-center border-l border-gray-200 pl-6 space-x-4">
            <router-link to="/login" class="text-gray-600 hover:text-gray-900 flex items-center px-4 py-2 rounded-md hover:bg-gray-50 transition-colors">
              Log in
            </router-link>
            <router-link to="/register" class="text-white bg-indigo-600 hover:bg-indigo-700 px-4 py-2 rounded-md transition-colors">
              Register
            </router-link>
          </div>
        </nav>
      </div>
    </div>
  </header>
</template>
