interface FrontendEnvConfig {
    apiBaseUrl: string;
}

const DEFAULT_API_BASE_URL = `http://${location.hostname}:8000`;

export const frontendEnv: FrontendEnvConfig = {
    apiBaseUrl: import.meta.env.VITE_API_BASE_URL ?? DEFAULT_API_BASE_URL,
};
