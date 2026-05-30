import axios from "axios";
import { frontendEnv } from "../config/env";

const apiBaseUrl = frontendEnv.apiBaseUrl;

export const api = axios.create({
    baseURL: `${apiBaseUrl}/`,
    timeout: 10000,
    headers: {
        "Content-Type": "application/json",
    },
});

export { apiBaseUrl };
