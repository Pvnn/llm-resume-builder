<script setup>
import api from '@/lib/axios';
import { useRouter } from 'vue-router';
import { useAuthStore } from '@/stores/auth';
const authStore = useAuthStore()
const router = useRouter()
const props = defineProps({
  id: {
    type: String,
    required: true,
    validator: (value) => value && value.length > 0
  },
  name: {
    type: String,
    required: true,
    validator: (value) => value && value.length > 0
  },
  description: {
    type: String,
    required: true
  },
  rating: {
    type: [String, Number],
    required: true,
    validator: (value) => !isNaN(parseFloat(value))
  }
});
async function goToFormorEdit(){
  const user_data = authStore.user.user_data;
  if(user_data){
    const payload = {
      template_id : parseInt(props.id),
      data : user_data,
    }
    try{
      const response = await api.post('/resumes/generate-latex', payload)
      router.push({ name: 'Edit', params: { resume_id :response.data.resume_id } })
    }catch(error){
      console.error('Failed to route because of :', error)
    }
  }else{
    router.push({ name: 'Form', params: { id :props.id } })
  }
}
</script>

<template>
  <div class="template-card overflow-hidden rounded-lg bg-white shadow-sm border border-slate-200 transition-all hover:shadow-md">
    <div class="card-content p-5">
      <div class="mb-3 h-32 overflow-hidden rounded bg-slate-100">
        <img
          :src="`https://via.placeholder.com/300x200?text=${name}`"
          :alt="`${name} preview`"
          class="h-full w-full object-cover"
        />
      </div>
      <h3 class="mb-1 text-lg font-medium text-slate-900">{{ name }}</h3>
      <p class="description mb-3 text-sm text-slate-600">{{ description }}</p>
      <div class="flex items-center">
        <div class="flex text-yellow-400">
          <svg v-for="i in Math.floor(parseFloat(rating))" :key="`star-${i}`" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" class="h-4 w-4">
            <path
              fill-rule="evenodd"
              d="M10.788 3.21c.448-1.077 1.976-1.077 2.424 0l2.082 5.007 5.404.433c1.164.093 1.636 1.545.749 2.305l-4.117 3.527 1.257 5.273c.271 1.136-.964 2.033-1.96 1.425L12 18.354 7.373 21.18c-.996.608-2.231-.29-1.96-1.425l1.257-5.273-4.117-3.527c-.887-.76-.415-2.212.749-2.305l5.404-.433 2.082-5.006z"
              clip-rule="evenodd"
            ></path>
          </svg>
          <svg v-if="parseFloat(rating) % 1 >= 0.5" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" class="h-4 w-4">
            <path
              fill-rule="evenodd"
              d="M10.788 3.21c.448-1.077 1.976-1.077 2.424 0l2.082 5.007 5.404.433c1.164.093 1.636 1.545.749 2.305l-4.117 3.527 1.257 5.273c.271 1.136-.964 2.033-1.96 1.425L12 18.354 7.373 21.18c-.996.608-2.231-.29-1.96-1.425l1.257-5.273-4.117-3.527c-.887-.76-.415-2.212.749-2.305l5.404-.433 2.082-5.006z"
              clip-rule="evenodd"
            ></path>
          </svg>
        </div>
        <span class="ml-1 text-xs font-medium text-slate-700">{{ rating }}</span>
      </div>
    </div>
    <div class="border-t border-slate-100 p-4">
      <button class="w-full rounded-md bg-violet-600 px-3 py-1.5 text-xs font-medium text-white hover:bg-violet-700" style="cursor: pointer;" @click="goToFormorEdit">
        Use this template
      </button>
    </div>
  </div>
</template>
