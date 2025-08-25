<script setup>
  import api from '@/lib/axios';
  import { onMounted, defineProps, ref } from 'vue';
  import Header from '@/components/Header.vue';
  import MarkdownRenderer from '@/components/MarkdownRenderer.vue';

  const is_resume_fetched = ref(false);
  const chatStarted = ref(false);
  const messages = ref([
    {
      id: 1,
      type: 'ai',
      content: ["Hi there! I'm your AI resume assistant. I can help enhance your resume with professional language, better formatting, and tailored content for your target roles."],
      timestamp: new Date()
    }
  ]);
  const newMessage = ref('');
  const isTyping = ref(false);
  const chatContainer = ref(null);
  const pdfBlobUrl = ref(null);
  const props = defineProps({
    resume_id: String
  });

  const fetchAndRenderResume = async () =>{
    try {
      // const response = await api.get(`/resumes/${props.resume_id}`);
      // fetched_latex.value = response.data;
      const response = await api.get(`/resumes/pdf/${props.resume_id}?t=${Date.now()}`, {
        responseType: 'blob'
      });
      const blob = new Blob([response.data], { type: 'application/pdf' });
      if (pdfBlobUrl.value) {
        URL.revokeObjectURL(pdfBlobUrl.value); // Free up memory
      }
      pdfBlobUrl.value = URL.createObjectURL(blob);
      is_resume_fetched.value = true;
      console.log('Resume fetched and rendered successfully');
    } catch (error) {
      console.error('Error fetching resume:', error);
      try{
        const response1 = await api.post('/resumes/compile', {"resume_id" : props.resume_id} );
        const response = await api.get(`/resumes/pdf/${props.resume_id}?t=${Date.now()}`, {
          responseType: 'blob'
        });
        const blob = new Blob([response.data], { type: 'application/pdf' });
        if (pdfBlobUrl.value) {
          URL.revokeObjectURL(pdfBlobUrl.value); // Free up memory
        }
        pdfBlobUrl.value = URL.createObjectURL(blob);
        is_resume_fetched.value = true;
        console.log('Resume fetched and rendered successfully');
      }catch(error){
        console.error('Failed to ompile resume pdf :', error)
      }
    }
  }

  onMounted(fetchAndRenderResume);

  const startChat = () => {
    chatStarted.value = true;
  };

  // Improved scroll to bottom function
  const scrollToBottom = () => {
    setTimeout(() => {
      if (chatContainer.value) {
        chatContainer.value.scrollTop = chatContainer.value.scrollHeight;
      }
    }, 50);
  };

  const sendMessage = async () => {
    if (!newMessage.value.trim()) return;
    
    // Add user message
    messages.value.push({
      id: messages.value.length + 1,
      type: 'user',
      content: formatResponse(newMessage.value),
      timestamp: new Date()
    });
    
    const userQuery = newMessage.value;
    newMessage.value = '';
    
    // Show AI is typing
    isTyping.value = true;
    
    // Scroll to bottom of chat after adding user message
    scrollToBottom();
    
    //  AI response API call
    try{
      const response = await api.post('/llm/chat', {
        message: userQuery,
        resume_id: props.resume_id
      });
      const aiResponse = response.data.reply.follow_up
      console.log('AI Response:', aiResponse); 
      if(response.data.reply.modify_resume) {
        console.log('Resume latex updated. Initaite recompilation of resume.');
        pdfBlobUrl.value = null; // Reset the PDF URL to trigger re-fetch
        is_resume_fetched.value = false; // Reset the fetched state
        //initiate recompilation of resume on backend
        const recompilationResponse = await api.post('/resumes/compile', {
          resume_id: props.resume_id
        });
        await fetchAndRenderResume(); // Re-fetch the resume
      }
      messages.value.push({
        id: messages.value.length + 1,
        type: 'ai',
        content: formatResponse(aiResponse),
        timestamp: new Date()
      });
      isTyping.value = false;

    }catch (error) {
      console.error('Error sending message:', error);
      isTyping.value = false;
      return;
    }
    scrollToBottom();
  };

  const formatTime = (date) => {
    return new Date(date).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  function formatResponse(response) {
    if (typeof response === 'string') {
      return [response]; // user message
    }

    if (typeof response === 'object' && response !== null) {
      if ('message' in response) {
        return [response.message]; // single AI message
      }
      // multiple AI suggestions/questions
      return Object.keys(response)
        .sort()
        .map(k => `**${k}.** ${response[k]}`)
    }

    return [];
  }
</script>

<template>
  <div class="flex flex-col h-screen">
    <!-- Fixed header -->
    <Header class="flex-none" />
    
    <!-- Main content area with proper overflow handling -->
    <div class="flex flex-1 bg-gray-50 h-[calc(100vh-5rem)] overflow-hidden">
      <!-- Chat Area -->
      <div class="w-1/3 border-r border-gray-200 bg-white flex flex-col">
        <div class="p-4 border-b border-gray-200 bg-white flex-none">
          <h2 class="text-lg font-medium text-gray-900">AI Resume Enhancement</h2>
          <p class="text-sm text-gray-500">Get personalized suggestions to improve your resume</p>
        </div>
        
        <div v-if="!chatStarted" class="flex-1 flex flex-col items-center p-6 pt-20 overflow-y-auto">
          <div class="text-center max-w-sm">
            <div class="w-16 h-16 bg-indigo-100 rounded-full flex items-center justify-center mx-auto mb-4">
              <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
              </svg>
            </div>
            <h3 class="text-xl font-medium text-gray-900 mb-2">Let's Enhance Your Resume with AI</h3>
            <p class="text-gray-600 mb-6">Our AI assistant will analyze your resume and suggest improvements to help you stand out to employers.</p>
            <button @click="startChat" class="w-full px-4 py-2 bg-indigo-600 text-white rounded-md hover:bg-indigo-700 transition-colors">
              Start AI Enhancement
            </button>
          </div>
        </div>
        
        <div v-else class="flex-1 flex flex-col h-full overflow-hidden">
          <!-- Chat Messages with proper scrolling -->
          <div ref="chatContainer" class="flex-1 p-4 overflow-y-auto h-0 min-h-0">
            <div v-for="message in messages" :key="message.id" class="mb-4">
              <div :class="[
                'max-w-xs rounded-lg p-3', 
                message.type === 'user' ? 'bg-indigo-600 text-white ml-auto rounded-br-none' : 'bg-gray-100 text-gray-800 rounded-bl-none'
              ]">
                <!-- {{ message.content }} -->
                  <div v-for="normalized_msg in message.content">
                    <MarkdownRenderer :content="normalized_msg" />
                  </div>
              </div>
              <div :class="[
                'text-xs mt-1 text-gray-500',
                message.type === 'user' ? 'text-right' : 'text-left'
              ]">
                {{ formatTime(message.timestamp) }}
              </div>
            </div>
            
            <div v-if="isTyping" class="flex items-center space-x-1 mt-2">
              <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
              <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.2s"></div>
              <div class="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style="animation-delay: 0.4s"></div>
            </div>
          </div>
          
          <!-- Message Input - Fixed at bottom -->
          <div class="p-4 border-t border-gray-200 flex-none">
            <form @submit.prevent="sendMessage" class="flex items-center">
              <input 
                v-model="newMessage" 
                type="text" 
                placeholder="Ask about improving your resume..." 
                class="flex-1 border border-gray-300 rounded-l-md h-10 px-3 focus:outline-none focus:border-indigo-500"
              />
              <button 
                type="submit" 
                class="bg-indigo-600 text-white px-4 h-10 rounded-r-md hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 flex items-center justify-center"
              >
                <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
                  <path fill-rule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clip-rule="evenodd" />
                </svg>
              </button>
            </form>
          </div>
        </div>
      </div>
      
      <!-- Preview area - Taking all available space -->
      <div class="flex-1 flex flex-col">
        <div class="p-4 border-b border-gray-200 bg-white flex-none">
          <h2 class="text-lg font-medium text-gray-900">Resume Preview</h2>
          <p class="text-sm text-gray-500">See how your resume looks in real-time</p>
        </div>
        
        <div class="flex-1 flex overflow-hidden">
          <!-- PDF Preview Container - Taking full width and height -->
          <div class="w-full h-full flex flex-col">
            <div class="bg-gray-800 text-white px-4 py-2 flex items-center justify-between flex-none">
              <div class="text-sm">resume.pdf</div>
              <div class="flex items-center space-x-2">
                <button class="p-1 hover:bg-gray-700 rounded">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
                  </svg>
                </button>
                <button class="p-1 hover:bg-gray-700 rounded">
                  <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
                  </svg>
                </button>
              </div>
            </div>
            
            <!-- PDF Content with proper scrolling -->
            <div class="flex-1 bg-gray-200 overflow-y-auto">
              <div class="bg-white mx-auto min-h-full p-2">
                <div v-if="pdfBlobUrl" class=" p-4 rounded-xl">
                  <!-- This will be replaced with your PDF rendering -->
                  <iframe :src="pdfBlobUrl" scrolling="no" class="w-full h-[80vh] rounded-xl shadow-lg border border-gray-300" width="100%" height="600px" />
                </div>
                <div v-else class="flex items-center justify-center h-full">
                  <div class="text-center">
                    <div class="w-10 h-10 border-t-2 border-indigo-600 border-solid rounded-full animate-spin mx-auto mb-4"></div>
                    <p class="text-gray-600">Loading resume...</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* Custom scrollbar for chat */
.overflow-y-auto::-webkit-scrollbar {
  width: 6px;
}

.overflow-y-auto::-webkit-scrollbar-track {
  background: #f1f1f1;
}

.overflow-y-auto::-webkit-scrollbar-thumb {
  background: #ddd;
  border-radius: 3px;
}

.overflow-y-auto::-webkit-scrollbar-thumb:hover {
  background: #ccc;
}

/* Animation for typing indicator */
@keyframes bounce {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-4px);
  }
}

.animate-bounce {
  animation: bounce 1s infinite;
}
</style>