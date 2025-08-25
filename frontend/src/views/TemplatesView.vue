<script setup>
import { ref, onMounted } from 'vue';
import TemplateCard from '@/components/TemplateCard.vue';
import Header from '@/components/Header.vue';
import api from '@/lib/axios';

// Make templates reactive and start as empty array
const templates = ref([]);
const isLoading = ref(true);
const error = ref(null);

// Load templates after component mounts
onMounted(async () => {
  try {
    const response = await api.get('/resumes/templates/all');
    const transformedData = response.data.map(item => ({
      id: String(item.id || item.template_id || ''),
      name: item.name || item.title || '',
      description: item.description || '',
      rating: String(item.rating || '0'),
      category: item.category || 'all'
    }));
    
    templates.value = transformedData;
    console.log('Transformed templates:', transformedData);
  } catch (err) {
    error.value = 'Failed to load templates';
    console.error('API Error:', err);
  } finally {
    isLoading.value = false;
  }
});

// Filter functionality
const categories = ['all', 'tech', 'finance', 'creative', 'academic'];
const activeCategory = ref('all');

// Search functionality
const searchQuery = ref('');

const filteredTemplates = () => {
  let result = templates.value; // ✅ Added .value
  
  // Filter by category
  if (activeCategory.value !== 'all') {
    result = result.filter(template => template.category === activeCategory.value);
  }
  
  // Filter by search query
  if (searchQuery.value.trim()) {
    const query = searchQuery.value.toLowerCase().trim();
    result = result.filter(template => 
      template.name.toLowerCase().includes(query) ||
      template.description.toLowerCase().includes(query)
    );
  }
  
  return result;
};

const setCategory = (category) => {
  activeCategory.value = category;
};
</script>


<template>
  <div class="min-h-screen bg-slate-50">
    <!-- Navigation -->
    <Header/>
    <!-- Loading State -->
    <div v-if="isLoading" class="flex justify-center items-center min-h-screen">
      <div class="text-center">
        <div class="animate-spin rounded-full h-12 w-12 border-b-2 border-violet-600 mx-auto mb-4"></div>
        <p class="text-slate-600">Loading templates...</p>
      </div>
    </div>

    <!-- Error State -->
    <div v-else-if="error" class="flex justify-center items-center min-h-screen">
      <div class="text-center">
        <p class="text-red-600 mb-4">{{ error }}</p>
        <button @click="location.reload()" class="bg-violet-600 text-white px-4 py-2 rounded">
          Retry
        </button>
      </div>
    </div>

    <main v-else-if="templates.length > 0">
      <!-- Hero Section -->
      <section class="py-16 md:py-24">
        <div class="container mx-auto px-4 text-center">
          <h1 class="mb-6 text-4xl font-bold tracking-tight text-slate-900 md:text-5xl lg:text-6xl">
            Professional Resume Templates
          </h1>
          <p class="mx-auto mb-10 max-w-2xl text-lg text-slate-600">
            Browse our collection of ATS-optimized, LaTeX templates designed to help you stand out to employers.
          </p>

          <!-- Search bar -->
          <div class="mx-auto mb-12 max-w-md">
            <div class="relative">
              <div class="pointer-events-none absolute inset-y-0 left-0 flex items-center pl-3">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-slate-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
                </svg>
              </div>
              <input
                v-model="searchQuery"
                type="text"
                placeholder="Search templates..."
                class="w-full rounded-md border border-slate-200 bg-white py-2 pl-10 pr-4 shadow-sm focus:border-violet-500 focus:outline-none focus:ring-1 focus:ring-violet-500"
              />
            </div>
          </div>
        </div>
      </section>

      <!-- Category Filters -->
      <section class="mb-12">
        <div class="container mx-auto px-4">
          <div class="flex flex-wrap justify-center gap-2">
            <button
              v-for="category in categories"
              :key="category"
              @click="setCategory(category)"
              :class="[
                'rounded-full px-4 py-2 text-sm font-medium transition-colors',
                activeCategory === category
                  ? 'bg-violet-600 text-white'
                  : 'bg-white text-slate-700 hover:bg-slate-100 border border-slate-200'
              ]"
            >
              {{ category.charAt(0).toUpperCase() + category.slice(1) }}
            </button>
          </div>
        </div>
      </section>

      <!-- Featured Template -->
      <section class="mb-16">
        <div class="container mx-auto px-4">
          <div class="overflow-hidden rounded-lg bg-white shadow-md">
            <div class="md:flex">
              <div class="p-8 md:w-1/2">
                <div class="mb-4 inline-block rounded-full bg-violet-100 px-3 py-1 text-xs font-medium text-violet-800">
                  Featured Template
                </div>
                <h2 class="mb-4 text-2xl font-bold text-slate-900">Jake's Resume</h2>
                <p class="mb-6 text-slate-600">
                  Our most popular tech template. ATS optimized with a clean, professional design that highlights your
                  skills and experience effectively.
                </p>
                <div class="mb-6 flex items-center">
                  <div class="flex text-yellow-400">
                    <svg v-for="i in 5" :key="i" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="currentColor" class="h-5 w-5">
                      <path
                        fill-rule="evenodd"
                        d="M10.788 3.21c.448-1.077 1.976-1.077 2.424 0l2.082 5.007 5.404.433c1.164.093 1.636 1.545.749 2.305l-4.117 3.527 1.257 5.273c.271 1.136-.964 2.033-1.96 1.425L12 18.354 7.373 21.18c-.996.608-2.231-.29-1.96-1.425l1.257-5.273-4.117-3.527c-.887-.76-.415-2.212.749-2.305l5.404-.433 2.082-5.006z"
                        clip-rule="evenodd"
                      ></path>
                    </svg>
                  </div>
                  <span class="ml-2 font-medium text-slate-700">5.0</span>
                </div>
                <button class="rounded-md bg-violet-600 px-4 py-2 text-sm font-medium text-white hover:bg-violet-700">
                  Use this template
                </button>
              </div>
              <div class="md:w-1/2 p-6">
                <div class="overflow-hidden rounded-lg bg-slate-100">
                  <img
                    src="https://via.placeholder.com/500x400"
                    alt="Featured template preview"
                    class="h-full w-full object-cover"
                  />
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Templates Grid -->
      <section class="pb-20">
        <div class="container mx-auto px-4">
          <h2 class="mb-8 text-2xl font-bold text-slate-900">All Templates</h2>

          <div class="grid grid-cols-1 gap-6 md:gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
            <TemplateCard
              v-for="template in filteredTemplates()"
              :key="template.id"
              :id="template.id"
              :name="template.name"
              :description="template.description"
              :rating="template.rating"
            />
          </div>
          
          <!-- Empty state -->
          <div v-if="filteredTemplates().length === 0" class="text-center py-12">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-16 w-16 mx-auto text-slate-400 mb-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9.172 16.172a4 4 0 015.656 0M9 10h.01M15 10h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <h4 class="text-xl font-medium text-slate-900 mb-2">No templates found</h4>
            <p class="text-slate-500">Try changing your filters or search term</p>
          </div>
        </div>
      </section>

      <!-- Call to Action -->
      <section class="bg-white py-16">
        <div class="container mx-auto px-4 text-center">
          <h2 class="mb-4 text-3xl font-bold text-slate-900">Can't find what you're looking for?</h2>
          <p class="mx-auto mb-8 max-w-2xl text-lg text-slate-600">
            We offer custom template solutions tailored to your specific needs. Let us know what you're looking for.
          </p>
          <button class="rounded-md bg-violet-600 px-6 py-3 text-base font-medium text-white hover:bg-violet-700">
            Request a custom template
          </button>
        </div>
      </section>
    </main>

    <!-- Footer -->
    <footer class="border-t border-slate-200 bg-white py-8">
      <div class="container mx-auto px-4 text-center text-slate-500">
        <p>© {{ new Date().getFullYear() }} Papyr. All rights reserved.</p>
      </div>
    </footer>
  </div>
</template>

<style>
/* Custom styles can be added here if needed */
/* Most styling is handled by Tailwind classes */

/* Ensure smooth transitions */
.transition-all {
  transition-property: all;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
  transition-duration: 300ms;
}

/* Custom violet colors to match the design */
:root {
  --color-violet-50: #f5f3ff;
  --color-violet-100: #ede9fe;
  --color-violet-600: #7c3aed;
  --color-violet-700: #6d28d9;
}

/* Normalize template card heights */
.grid .template-card {
  display: flex;
  flex-direction: column;
  height: 280px; /* Fixed height for all cards */
}

.grid .template-card .card-content {
  flex: 1;
  overflow: hidden;
}

.grid .template-card .description {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
