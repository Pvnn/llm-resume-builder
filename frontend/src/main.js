import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'

const app = createApp(App)
const pinia = createPinia()
import { createPersistedState } from 'pinia-plugin-persistedstate'
pinia.use(createPersistedState())
app.use(pinia)
app.use(router)

app.mount('#app')
