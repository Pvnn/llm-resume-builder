<script setup>
  import { ref } from 'vue';
  import { useRouter, useRoute } from 'vue-router';
  import { useAuthStore } from '@/stores/auth';
  const username = ref('');
  const password = ref('');
  const router = useRouter();
  const auth = useAuthStore();
  const route = useRoute(); 
  const submit= async ()=>{
    if (username.value && password.value) {
      // Simulate a login request
      console.log('Logging in with:', username.value, password.value);
      try{
        await auth.login({username :username.value, password :password.value});
        const nextPath = route.query.next
        if (typeof nextPath === 'string' && nextPath.startsWith('/')) {
          router.push(nextPath)
        } else {
          router.push('/templates') // default page
        }
      }catch(e){
        console.error('Login failed:', e);
        alert('Login failed. Please try again.');
        return;
      }
    } else {
      alert('Please enter both username and password');
    }
  }
</script>
<template>
  <div class="min-h-screen flex items-center justify-center px-6 py-12 lg:px-8 flex-col ">
    <div class="sm:mx-auto sm:w-full sm:max-w-sm">
      <img class="m-auto h-10 w-40 object-cover" src="@/assets/logo.svg" alt="papyr" />
      <h2 class="mt-4 text-center text-2xl/9 font-bold tracking-tight text-gray-900">Sign in to your account</h2>
    </div>

    <div class="mt-10 sm:mx-auto sm:w-full sm:max-w-sm">
      <form @submit.prevent="submit" class="space-y-6">
        <div>
          <label for="username" class="block text-sm/6 font-medium text-gray-900">Username</label>
          <div class="mt-2">
            <input 
            v-model = "username"
            autocomplete="username"
            type="text" name="username" id="username" required class="block w-full rounded-md bg-white px-3 py-1.5 text-base text-gray-900 outline-1 -outline-offset-1 outline-gray-300 placeholder:text-gray-400 focus:outline-2 focus:-outline-offset-2 focus:outline-indigo-600 sm:text-sm/6" />
          </div>
        </div>

        <div>
          <div class="flex items-center justify-between">
            <label for="password" class="block text-sm/6 font-medium text-gray-900">Password</label>
            <div class="text-sm">
              <a href="#" class="font-semibold text-indigo-600 hover:text-indigo-500">Forgot password?</a>
            </div>
          </div>
          <div class="mt-2">
            <input
            v-model="password"
            type="password" name="password" id="password" autocomplete="current-password" required class="block w-full rounded-md bg-white px-3 py-1.5 text-base text-gray-900 outline-1 -outline-offset-1 outline-gray-300 placeholder:text-gray-400 focus:outline-2 focus:-outline-offset-2 focus:outline-indigo-600 sm:text-sm/6" />
          </div>
        </div>

        <div>
          <button 
          type="submit"
          class="flex w-full justify-center rounded-md bg-indigo-600 px-3 py-1.5 text-sm/6 font-semibold text-white shadow-xs hover:bg-indigo-500 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-600">Sign in</button>
        </div>
      </form>

      <p class="mt-10 text-center text-sm/6 text-gray-500">
        Don't have an account?
        {{ ' ' }}
        <router-link to="/register" class="font-semibold text-indigo-600 hover:text-indigo-500">Register</router-link>
      </p>
    </div>

  </div>
</template>