import { defineStore } from "pinia";
import api from '@/lib/axios'

export const useAuthStore = defineStore("auth",{
  state : () => ({
    user: null,
    accessToken: localStorage.getItem("access_token") || null,
    initialized : false,
  }),
  persist : true,

  getters : {
    isAuthenticated: (state) => !!state.accessToken,
  },

  actions : {
    initialize() {
      if (this.initialized) return

      const token = localStorage.getItem('access_token')
      if (token) {
        this.accessToken = token
        this.fetchUser().catch(() => {
          this.logout()  // token is bad, clear it
        })
      }

      this.initialized = true
    },
    async login({username, password}){
      try{
        const params = new URLSearchParams();
        params.append("username", username);
        params.append("password", password);
        const response = await api.post("/auth/token", params, {
          headers : {
            "Content-Type" : "application/x-www-form-urlencoded",
            "Accept" : "application/json",
          }
        });
        this.accessToken = response.data.access_token;
        localStorage.setItem("access_token", this.accessToken);
        await this.fetchUser();
      }catch (error) {
        console.error("Login failed:", error);
        throw error;
      }
    },
    async logout(){
      this.accessToken = null;
      this.user = null;
      localStorage.removeItem("access_token");
    },

    async fetchUser(){
      if(!this.accessToken)return;
      try{
        const response = await api.get("/auth/user", {
          headers : {
            Authorization: `Bearer ${this.accessToken}`,
          }
        })
        const user = response.data;
        this.user = user;

      }catch (error) {
        console.error("Failed to fetch user:", error);
        throw error;
      }
    }
  },
})