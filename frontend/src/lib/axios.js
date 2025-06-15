import  axios  from "axios";
import { useAuthStore } from "../stores/auth";

const api = axios.create({
  baseURL : '/api',
  timeout: 1000000,
});

api.interceptors.request.use(
  (config) => {
    const auth = useAuthStore();
    if (auth.accessToken) {
      config.headers['Authorization'] = `Bearer ${auth.accessToken}`;
    }
    return config;
  }
)

export default api