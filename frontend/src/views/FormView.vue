<script setup>
  import { ref } from 'vue';
  import Header from '@/components/Header.vue';
  import api from "@/lib/axios"
  import { useRouter } from 'vue-router'

  const router = useRouter()
  const props =defineProps({
    id: String
  });
  const formData = ref({
    name: '',
    email: '',
    phone: '',
    city : '',
    role: '',
    linkedin: '',
    github: '',
    education: [
      { institution: '', degree: '', date: '', details: '' }
    ],
    experience: [
      { company: '', role: '', year:'', description: '' }
    ],
    skills: [
      { category: '', skills: '' }
    ],
    project: [
      {title: '', technologies: '', year: '', description: ''}
    ],
    certification: [
      {name: '', provider: '', year: '', description: ''}
    ],
    publication: [
      {title: '', authors: '', year: '', journal_or_conference: '', link :'', description: ''}
    ],
    summary: '', 
  });
  const addEducation = () => {
    formData.value.education.push({ institution: '', degree: '', date: '', details: '' });
  };
  const addExperience = () => {
    formData.value.experience.push({ company: '', role: '', year: '', description: '' });
  };
  const addProject = () => {
    formData.value.project.push({title: '', technologies: '', year: '', description: ''});
  };
  const addCertifcation = () => {
    formData.value.certification.push({name: '', provider: '', year: '', description: ''});
  };
  const addPublication = () => {
    formData.value.publication.push({title: '', authors: '', year: '', journal_or_conference: '', link :'', description: ''});
  };
  async function submitForm(){
    const payload = {
      template_id : parseInt(props.id),
      data : formData.value,
    }
    const save_payload = {
      data : formData.value
    }
    try{
      const response1 = await api.post('/user/save', save_payload)
      if(props.id){
        const response = await api.post('/resumes/generate-latex', payload)
        router.push({ name: 'Edit', params: { resume_id :response.data.resume_id } })
      }

    }catch(error){
      console.error('Failed to save resume:', error)
    }
  }
</script>
<template>
  <Header />
  <div class="max-w-4xl mx-auto p-6 font-inter">
    <div class="mb-8">
      <h1 class="text-3xl font-bold text-gray-900 mb-2">Tell us about yourself</h1>
      <p class="text-gray-600">Fill in your details to create a professional resume</p>
    </div>

    <form class="space-y-8" @submit.prevent="submitForm">
      <!-- Basic Info Section -->
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <h2 class="text-xl font-semibold text-gray-900 mb-4">Personal Information</h2>
        
        <div class="grid grid-cols-12 gap-4 mb-4">
          <div class="col-span-12 md:col-span-6">
            <label class="block mb-2 text-sm font-medium text-gray-700">Name</label>
            <input v-model="formData.name" type="text" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
          </div>

          <div class="col-span-12 md:col-span-6">
            <label class="block mb-2 text-sm font-medium text-gray-700">Email</label>
            <input v-model="formData.email" type="email" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
          </div>
        </div>

        <div class="grid grid-cols-12 gap-4 mb-4">
          <div class="col-span-12 md:col-span-6">
            <label class="block mb-2 text-sm font-medium text-gray-700">Phone</label>
            <input v-model="formData.phone" type="text" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
          </div>

          <div class="col-span-12 md:col-span-6">
            <label class="block mb-2 text-sm font-medium text-gray-700">City</label>
            <input v-model="formData.city" type="text" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
          </div>
        </div>
        
        <div class="grid grid-cols-12 gap-4">
          <div class="col-span-12 md:col-span-6">
            <label class="block mb-2 text-sm font-medium text-gray-700">GitHub</label>
            <div class="relative">
              <div class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-gray-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7A3.37 3.37 0 0 0 9 18.13V22"></path>
                </svg>
              </div>
              <input v-model="formData.github" type="text" class="w-full p-2.5 pl-10 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" placeholder="username" />
            </div>
          </div>

          <div class="col-span-12 md:col-span-6">
            <label class="block mb-2 text-sm font-medium text-gray-700">LinkedIn</label>
            <div class="relative">
              <div class="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none">
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-gray-400" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path>
                  <rect x="2" y="9" width="4" height="12"></rect>
                  <circle cx="4" cy="4" r="2"></circle>
                </svg>
              </div>
              <input v-model="formData.linkedin" type="text" class="w-full p-2.5 pl-10 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" placeholder="username" />
            </div>
          </div>
        </div>
      </div>

      <!-- Education Section -->
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <div class="flex justify-between items-center mb-4">
          <h2 class="text-xl font-semibold text-gray-900">Education</h2>
          <button
            type="button"
            @click="addEducation"
            class="inline-flex items-center px-4 py-2 bg-indigo-600 text-white text-sm font-medium rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 transition-colors"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-1" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M10 5a1 1 0 011 1v3h3a1 1 0 110 2h-3v3a1 1 0 11-2 0v-3H6a1 1 0 110-2h3V6a1 1 0 011-1z" clip-rule="evenodd" />
            </svg>
            Add Education
          </button>
        </div>

        <div v-for="(edu, index) in formData.education" :key="index" class="mb-6 p-4 bg-gray-50 rounded-md border border-gray-200">
          <div class="flex justify-between items-center mb-3">
            <h3 class="font-medium text-gray-700">Education {{ index+1 }}</h3>
          </div>
          
          <div class="grid grid-cols-12 gap-4">
            <div class="col-span-12 md:col-span-5">
              <label class="block mb-2 text-sm font-medium text-gray-700">Institution</label>
              <input v-model="edu.institution" placeholder="University/College name" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12 md:col-span-5">
              <label class="block mb-2 text-sm font-medium text-gray-700">Degree</label>
              <input v-model="edu.degree" placeholder="e.g. Bachelor of Science" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12 md:col-span-2">
              <label class="block mb-2 text-sm font-medium text-gray-700">Year</label>
              <input v-model="edu.date" placeholder="2023" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12">
              <label class="block mb-2 text-sm font-medium text-gray-700">Details</label>
              <textarea v-model="edu.details" placeholder="Additional information about your education" rows="3" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors"></textarea>
            </div>
          </div>
        </div>
      </div>

      <!-- Experience Section -->
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <div class="flex justify-between items-center mb-4">
          <h2 class="text-xl font-semibold text-gray-900">Experience</h2>
          <button
            type="button"
            @click="addExperience"
            class="inline-flex items-center px-4 py-2 bg-indigo-600 text-white text-sm font-medium rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 transition-colors"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-1" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M10 5a1 1 0 011 1v3h3a1 1 0 110 2h-3v3a1 1 0 11-2 0v-3H6a1 1 0 110-2h3V6a1 1 0 011-1z" clip-rule="evenodd" />
            </svg>
            Add Experience
          </button>
        </div>

        <div v-for="(exp, index) in formData.experience" :key="index" class="mb-6 p-4 bg-gray-50 rounded-md border border-gray-200">
          <div class="flex justify-between items-center mb-3">
            <h3 class="font-medium text-gray-700">Experience {{ index+1 }}</h3>
          </div>
          
          <div class="grid grid-cols-12 gap-4">
            <div class="col-span-12 md:col-span-5">
              <label class="block mb-2 text-sm font-medium text-gray-700">Company</label>
              <input v-model="exp.company" placeholder="Company name" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12 md:col-span-5">
              <label class="block mb-2 text-sm font-medium text-gray-700">Role</label>
              <input v-model="exp.role" placeholder="e.g. Software Engineer" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12 md:col-span-2">
              <label class="block mb-2 text-sm font-medium text-gray-700">Year</label>
              <input v-model="exp.year" placeholder="2023" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12">
              <label class="block mb-2 text-sm font-medium text-gray-700">Description</label>
              <textarea v-model="exp.description" placeholder="Describe your responsibilities and achievements" rows="4" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors"></textarea>
            </div>
          </div>
        </div>
      </div>

      <!-- Projects Section -->
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-200">
        <div class="flex justify-between items-center mb-4">
          <h2 class="text-xl font-semibold text-gray-900">Projects</h2>
          <button
            type="button"
            @click="addProject"
            class="inline-flex items-center px-4 py-2 bg-indigo-600 text-white text-sm font-medium rounded-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 transition-colors"
          >
            <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 mr-1" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M10 5a1 1 0 011 1v3h3a1 1 0 110 2h-3v3a1 1 0 11-2 0v-3H6a1 1 0 110-2h3V6a1 1 0 011-1z" clip-rule="evenodd" />
            </svg>
            Add Project
          </button>
        </div>

        <div v-for="(prj, index) in formData.project" :key="index" class="mb-6 p-4 bg-gray-50 rounded-md border border-gray-200">
          <div class="flex justify-between items-center mb-3">
            <h3 class="font-medium text-gray-700">Project {{ index+1 }}</h3>
          </div>
          
          <div class="grid grid-cols-12 gap-4">
            <div class="col-span-12 md:col-span-5">
              <label class="block mb-2 text-sm font-medium text-gray-700">Title</label>
              <input v-model="prj.title" placeholder="Project title" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12 md:col-span-5">
              <label class="block mb-2 text-sm font-medium text-gray-700">Technologies</label>
              <input v-model="prj.technologies" placeholder="e.g. React, Node.js, MongoDB" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12 md:col-span-2">
              <label class="block mb-2 text-sm font-medium text-gray-700">Year</label>
              <input v-model="prj.year" placeholder="2023" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors" />
            </div>
            
            <div class="col-span-12">
              <label class="block mb-2 text-sm font-medium text-gray-700">Description</label>
              <textarea v-model="prj.description" placeholder="Describe your project, its purpose, and your role" rows="4" class="w-full p-2.5 border border-gray-300 rounded-md focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition-colors"></textarea>
            </div>
          </div>
        </div>
      </div>

      <!-- Submit Button -->
      <div class="flex justify-end">
        <button
          type="submit"
          class="px-8 py-3 bg-indigo-600 text-white rounded-md hover:bg-indigo-700 transition-colors text-lg font-medium focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
        >
          Save & Continue
        </button>
      </div>
    </form>
  </div>
</template>

<style scoped>
/* Import Inter font to match the overall theme */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.font-inter {
  font-family: 'Inter', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, 
    "Helvetica Neue", Arial, "Noto Sans", sans-serif, "Apple Color Emoji", 
    "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
}

/* Smooth transitions */
.transition-colors {
  transition-property: background-color, border-color, color, fill, stroke;
  transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
  transition-duration: 150ms;
}
</style>