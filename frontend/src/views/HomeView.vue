<script setup>
  import Header from '@/components/Header.vue';
</script>
<template>
  <div class="min-h-screen font-inter text-gray-900">
    <!-- Enhanced Modern Header -->
    <Header />

    <!-- Hero Section -->
    <section class="bg-gradient-to-br from-indigo-50 via-purple-50 to-purple-100 py-20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="text-center max-w-4xl mx-auto">
          <h1 class="text-5xl sm:text-6xl font-extrabold tracking-tight text-gray-900 mb-6">
            Create perfect resumes with LaTeX
          </h1>
          <p class="text-xl text-gray-600 mb-10 max-w-3xl mx-auto">
            Our AI-powered platform generates professional LaTeX resumes without the complexity. Get perfectly formatted documents that help you stand out to employers.
          </p>
          <div class="flex flex-col sm:flex-row justify-center gap-4">
            <button class="px-8 py-3 bg-indigo-600 text-white rounded-md hover:bg-indigo-700 transition-colors text-lg font-medium">
              Get started
            </button>
            <button class="px-8 py-3 border border-gray-300 rounded-md hover:bg-white transition-colors text-lg font-medium flex items-center justify-center">
              Learn more
              <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 ml-2" viewBox="0 0 20 20" fill="currentColor">
                <path fill-rule="evenodd" d="M10.293 5.293a1 1 0 011.414 0l4 4a1 1 0 010 1.414l-4 4a1 1 0 01-1.414-1.414L12.586 11H5a1 1 0 110-2h7.586l-2.293-2.293a1 1 0 010-1.414z" clip-rule="evenodd" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- App Screenshot Section -->
    <section class="py-16 bg-white">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="bg-white rounded-lg shadow-xl overflow-hidden">
          <div class="flex items-center justify-between p-4 border-b border-gray-200">
            <div class="flex items-center space-x-2">
              <div class="w-3 h-3 bg-red-500 rounded-full"></div>
              <div class="w-3 h-3 bg-yellow-500 rounded-full"></div>
              <div class="w-3 h-3 bg-green-500 rounded-full"></div>
            </div>
            <div class="text-sm text-gray-500">papyr Resume Builder</div>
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
                <h3 class="text-lg font-medium">Resume Preview</h3>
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
    <section class="py-16 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid md:grid-cols-3 gap-8">
          <div class="bg-white p-6 rounded-lg shadow-sm">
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
          
          <div class="bg-white p-6 rounded-lg shadow-sm">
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
          
          <div class="bg-white p-6 rounded-lg shadow-sm">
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
    <section class="py-16 bg-gray-50">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h2 class="text-3xl font-bold mb-4">Ready to create your professional resume?</h2>
        <p class="text-xl text-gray-600 max-w-3xl mx-auto mb-8">
          Join thousands of job seekers who have successfully landed their dream jobs with our LaTeX-powered resumes.
        </p>
        <div class="flex flex-col sm:flex-row justify-center gap-4">
          <button class="px-8 py-3 bg-indigo-600 text-white rounded-md hover:bg-indigo-700 transition-colors text-lg font-medium">
            Get started
          </button>
          <button class="px-8 py-3 border border-gray-300 rounded-md hover:bg-white transition-colors text-lg font-medium">
            View templates
          </button>
        </div>
      </div>
    </section>

    <!-- Footer -->
    <footer class="bg-white border-t border-gray-200 py-12">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        
        
        <div class="border-t border-gray-200 mt-0 pt-8 text-center text-gray-500">
          <p>&copy; {{ new Date().getFullYear() }} papyr. All rights reserved.</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<style>
/* Import Inter font which is commonly used in Tailwind CSS examples */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

.font-inter {
  font-family: 'Inter', ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, 
    "Helvetica Neue", Arial, "Noto Sans", sans-serif, "Apple Color Emoji", 
    "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji";
}
</style>