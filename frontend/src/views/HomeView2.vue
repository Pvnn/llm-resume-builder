<template>
  <div class="bg-white">
    <!-- Header with mobile menu functionality -->
    <header class="absolute inset-x-0 top-0 z-50">
      <nav class="flex items-center justify-between p-6 lg:px-8" aria-label="Global">
        <div class="flex lg:flex-1">
          <a href="#" class="-m-1.5 p-1.5">
            <span class="sr-only">LaTeXResume</span>
            <div class="text-2xl font-bold">
              <span class="text-indigo-600">LaTeX</span>Resume
              <span class="ml-2 text-xs px-2 py-1 bg-indigo-100 text-indigo-800 rounded-full uppercase tracking-wider font-semibold">Beta</span>
            </div>
          </a>
        </div>
        <div class="flex lg:hidden">
          <button type="button" class="-m-2.5 inline-flex items-center justify-center rounded-md p-2.5 text-gray-700" @click="mobileMenuOpen = true">
            <span class="sr-only">Open main menu</span>
            <Bars3Icon class="h-6 w-6" aria-hidden="true" />
          </button>
        </div>
        <div class="hidden lg:flex lg:gap-x-12">
          <a v-for="item in navigation" :key="item.name" :href="item.href" class="text-sm font-semibold text-gray-900">{{ item.name }}</a>
        </div>
        <div class="hidden lg:flex lg:flex-1 lg:justify-end">
          <a href="#" class="text-sm font-semibold text-gray-900">Log in <span aria-hidden="true">&rarr;</span></a>
        </div>
      </nav>
      <Dialog as="div" class="lg:hidden" @close="mobileMenuOpen = false" :open="mobileMenuOpen">
        <div class="fixed inset-0 z-50"></div>
        <DialogPanel class="fixed inset-y-0 right-0 z-50 w-full overflow-y-auto bg-white px-6 py-6 sm:max-w-sm sm:ring-1 sm:ring-gray-900/10">
          <div class="flex items-center justify-between">
            <a href="#" class="-m-1.5 p-1.5">
              <span class="sr-only">LaTeXResume</span>
              <div class="text-2xl font-bold">
                <span class="text-indigo-600">LaTeX</span>Resume
              </div>
            </a>
            <button type="button" class="-m-2.5 rounded-md p-2.5 text-gray-700" @click="mobileMenuOpen = false">
              <span class="sr-only">Close menu</span>
              <XMarkIcon class="h-6 w-6" aria-hidden="true" />
            </button>
          </div>
          <div class="mt-6 flow-root">
            <div class="-my-6 divide-y divide-gray-500/10">
              <div class="space-y-2 py-6">
                <a v-for="item in navigation" :key="item.name" :href="item.href" class="-mx-3 block rounded-lg px-3 py-2 text-base font-semibold text-gray-900 hover:bg-gray-50">{{ item.name }}</a>
              </div>
              <div class="py-6">
                <a href="#" class="-mx-3 block rounded-lg px-3 py-2.5 text-base font-semibold text-gray-900 hover:bg-gray-50">Log in</a>
              </div>
            </div>
          </div>
        </DialogPanel>
      </Dialog>
    </header>

    <!-- Hero Section with decorative elements -->
    <div class="relative isolate px-6 pt-14 lg:px-8">
      <div class="absolute inset-x-0 -top-40 -z-10 transform-gpu overflow-hidden blur-3xl sm:-top-80" aria-hidden="true">
        <div class="relative left-[calc(50%-11rem)] aspect-[1155/678] w-[36.125rem] -translate-x-1/2 rotate-[30deg] bg-gradient-to-tr from-[#ff80b5] to-[#9089fc] opacity-30 sm:left-[calc(50%-30rem)] sm:w-[72.1875rem]" style="clip-path: polygon(74.1% 44.1%, 100% 61.6%, 97.5% 26.9%, 85.5% 0.1%, 80.7% 2%, 72.5% 32.5%, 60.2% 62.4%, 52.4% 68.1%, 47.5% 58.3%, 45.2% 34.5%, 27.5% 76.7%, 0.1% 64.9%, 17.9% 100%, 27.6% 76.8%, 76.1% 97.7%, 74.1% 44.1%)"></div>
      </div>
      
      <div class="mx-auto max-w-2xl py-32 sm:py-48 lg:py-56">
        <div class="hidden sm:mb-8 sm:flex sm:justify-center">
          <div class="relative rounded-full px-3 py-1 text-sm text-gray-600 ring-1 ring-gray-900/10 hover:ring-gray-900/20">
            Professional LaTeX resumes made simple. <a href="#" class="font-semibold text-indigo-600"><span class="absolute inset-0" aria-hidden="true"></span>Learn more <span aria-hidden="true">&rarr;</span></a>
          </div>
        </div>
        <div class="text-center">
          <h1 class="text-5xl font-semibold tracking-tight text-balance text-gray-900 sm:text-7xl">Create perfect resumes with LaTeX</h1>
          <p class="mt-8 text-lg font-medium text-pretty text-gray-500 sm:text-xl">
            Our AI-powered platform generates professional LaTeX resumes without the complexity. Get perfectly formatted documents that help you stand out to employers.
          </p>
          <div class="mt-10 flex items-center justify-center gap-x-6">
            <a href="#" class="rounded-md bg-indigo-600 px-3.5 py-2.5 text-sm font-semibold text-white shadow-xs hover:bg-indigo-500 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-600">Get started</a>
            <a href="#" class="text-sm font-semibold text-gray-900">Learn more <span aria-hidden="true">→</span></a>
          </div>
        </div>
      </div>
      
      <div class="absolute inset-x-0 top-[calc(100%-13rem)] -z-10 transform-gpu overflow-hidden blur-3xl sm:top-[calc(100%-30rem)]" aria-hidden="true">
        <div class="relative left-[calc(50%+3rem)] aspect-[1155/678] w-[36.125rem] -translate-x-1/2 bg-gradient-to-tr from-[#ff80b5] to-[#9089fc] opacity-30 sm:left-[calc(50%+36rem)] sm:w-[72.1875rem]" style="clip-path: polygon(74.1% 44.1%, 100% 61.6%, 97.5% 26.9%, 85.5% 0.1%, 80.7% 2%, 72.5% 32.5%, 60.2% 62.4%, 52.4% 68.1%, 47.5% 58.3%, 45.2% 34.5%, 27.5% 76.7%, 0.1% 64.9%, 17.9% 100%, 27.6% 76.8%, 76.1% 97.7%, 74.1% 44.1%)"></div>
      </div>
    </div>

    <!-- App Screenshot Section -->
    <section class="py-24 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="bg-white rounded-xl shadow-2xl overflow-hidden">
          <div class="flex items-center justify-between p-4 border-b border-gray-200">
            <div class="flex items-center space-x-2">
              <div class="w-3 h-3 bg-red-500 rounded-full"></div>
              <div class="w-3 h-3 bg-yellow-500 rounded-full"></div>
              <div class="w-3 h-3 bg-green-500 rounded-full"></div>
            </div>
            <div class="text-sm text-gray-500">LaTeXResume Builder</div>
            <div class="w-16"></div>
          </div>
          <div class="grid md:grid-cols-2 border-b border-gray-200">
            <!-- Editor Panel -->
            <div class="p-6 border-r border-gray-200">
              <div class="mb-4">
                <h3 class="text-lg font-medium mb-2">Resume Content</h3>
                <div class="space-y-3">
                  <div class="space-y-1">
                    <label class="text-sm font-medium text-gray-700">Name</label>
                    <div class="h-8 bg-gray-100 rounded w-full"></div>
                  </div>
                  <div class="space-y-1">
                    <label class="text-sm font-medium text-gray-700">Professional Title</label>
                    <div class="h-8 bg-gray-100 rounded w-full"></div>
                  </div>
                  <div class="space-y-1">
                    <label class="text-sm font-medium text-gray-700">Experience</label>
                    <div class="h-24 bg-gray-100 rounded w-full"></div>
                  </div>
                  <div class="space-y-1">
                    <label class="text-sm font-medium text-gray-700">Education</label>
                    <div class="h-16 bg-gray-100 rounded w-full"></div>
                  </div>
                </div>
              </div>
            </div>
            
            <!-- Preview Panel -->
            <div class="p-6 bg-gray-50">
              <div class="mb-4 flex justify-between items-center">
                <h3 class="text-lg font-medium">LaTeX Preview</h3>
                <button class="px-3 py-1 bg-indigo-600 text-white text-sm rounded">Download PDF</button>
              </div>
              <div class="bg-white border border-gray-200 rounded-lg p-4 shadow-sm">
                <div class="border-b border-gray-200 pb-3 mb-3">
                  <div class="text-xl font-bold">John Doe</div>
                  <div class="text-gray-600">Software Engineer</div>
                </div>
                <div class="space-y-3 text-sm">
                  <div>
                    <div class="font-bold text-gray-700 mb-1">EXPERIENCE</div>
                    <div class="pl-3 border-l-2 border-gray-200">
                      <div class="font-medium">Senior Developer</div>
                      <div class="text-gray-600 text-xs">TechCorp Inc. | 2020-Present</div>
                      <div class="text-gray-700 mt-1">Led development of cloud-based applications...</div>
                    </div>
                  </div>
                  <div>
                    <div class="font-bold text-gray-700 mb-1">EDUCATION</div>
                    <div class="pl-3 border-l-2 border-gray-200">
                      <div class="font-medium">M.S. Computer Science</div>
                      <div class="text-gray-600 text-xs">University of Technology | 2018</div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div class="p-4 bg-gray-50 flex justify-between items-center">
            <div class="text-sm text-gray-500">AI suggestions enabled</div>
            <div class="flex items-center">
              <div class="w-10 h-5 bg-indigo-600 rounded-full relative mr-2">
                <div class="absolute right-0.5 top-0.5 bg-white w-4 h-4 rounded-full"></div>
              </div>
              <span class="text-sm">On</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section class="py-24 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center mb-16">
          <h2 class="text-3xl font-bold text-gray-900">Powerful Features</h2>
          <p class="mt-4 text-xl text-gray-500 max-w-3xl mx-auto">Everything you need to create professional resumes that stand out</p>
        </div>
        <div class="grid md:grid-cols-3 gap-8">
          <div class="bg-white p-8 rounded-xl shadow-sm">
            <div class="w-12 h-12 bg-indigo-100 rounded-full flex items-center justify-center mb-4">
              <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
              </svg>
            </div>
            <h3 class="text-lg font-medium mb-2">LaTeX Precision</h3>
            <p class="text-gray-600">
              Get perfectly formatted documents with professional typography and layout without learning LaTeX syntax.
            </p>
          </div>
          
          <div class="bg-white p-8 rounded-xl shadow-sm">
            <div class="w-12 h-12 bg-indigo-100 rounded-full flex items-center justify-center mb-4">
              <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
              </svg>
            </div>
            <h3 class="text-lg font-medium mb-2">AI Enhancement</h3>
            <p class="text-gray-600">
              Our AI analyzes your resume content and suggests improvements to make your experience stand out.
            </p>
          </div>
          
          <div class="bg-white p-8 rounded-xl shadow-sm">
            <div class="w-12 h-12 bg-indigo-100 rounded-full flex items-center justify-center mb-4">
              <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <h3 class="text-lg font-medium mb-2">Multiple Templates</h3>
            <p class="text-gray-600">
              Choose from a variety of professional LaTeX templates designed for different industries and career levels.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="py-24 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-3xl font-bold mb-4">Ready to create your professional resume?</h2>
        <p class="text-xl text-gray-600 max-w-3xl mx-auto mb-8">
          Join thousands of job seekers who have successfully landed their dream jobs with our LaTeX-powered resumes.
        </p>
        <div class="flex flex-col sm:flex-row justify-center gap-4">
          <a href="#" class="rounded-md bg-indigo-600 px-3.5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-indigo-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-600">Get started</a>
          <a href="#" class="rounded-md px-3.5 py-2.5 text-sm font-semibold ring-1 ring-inset ring-gray-300 hover:bg-gray-50">View templates</a>
        </div>
      </div>
    </section>

    <!-- Footer -->
    <footer class="bg-white border-t border-gray-200 py-12">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid md:grid-cols-4 gap-8">
          <div>
            <div class="text-2xl font-bold text-gray-900 mb-4">
              <span class="text-indigo-600">LaTeX</span>Resume
            </div>
            <p class="text-gray-500">
              AI-powered resume builder with LaTeX precision for job seekers who want to stand out.
            </p>
          </div>
          
          <div>
            <h3 class="text-sm font-semibold text-gray-400 uppercase tracking-wider mb-4">Product</h3>
            <ul class="space-y-3">
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Features</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Templates</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Pricing</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">FAQ</a></li>
            </ul>
          </div>
          
          <div>
            <h3 class="text-sm font-semibold text-gray-400 uppercase tracking-wider mb-4">Resources</h3>
            <ul class="space-y-3">
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Resume Tips</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Career Blog</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Interview Prep</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Job Search Guide</a></li>
            </ul>
          </div>
          
          <div>
            <h3 class="text-sm font-semibold text-gray-400 uppercase tracking-wider mb-4">Company</h3>
            <ul class="space-y-3">
              <li><a href="#" class="text-gray-600 hover:text-gray-900">About Us</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Contact</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Privacy Policy</a></li>
              <li><a href="#" class="text-gray-600 hover:text-gray-900">Terms of Service</a></li>
            </ul>
          </div>
        </div>
        
        <div class="border-t border-gray-200 mt-12 pt-8 text-center text-gray-500">
          <p>&copy; {{ new Date().getFullYear() }} LaTeXResume. All rights reserved.</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Dialog, DialogPanel } from '@headlessui/vue'
import { Bars3Icon, XMarkIcon } from '@heroicons/vue/24/outline'

const navigation = [
  { name: 'Product', href: '#product' },
  { name: 'Features', href: '#features' },
  { name: 'Marketplace', href: '#marketplace' },
  { name: 'Company', href: '#company' },
]

const mobileMenuOpen = ref(false)
</script>

<style>
/* Import Inter font which is commonly used in Tailwind CSS examples */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
  --font-family-sans: 'Inter', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, 
    "Helvetica Neue", Arial, "Noto Sans", sans-serif, "Apple Color Emoji", 
    "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
}

body {
  font-family: var(--font-family-sans);
}
</style>