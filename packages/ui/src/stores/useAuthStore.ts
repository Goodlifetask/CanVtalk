import { create } from 'zustand';
import { User, TokenResponse } from '@amicable/types';
import { apiClient } from '@amicable/api-client';

interface AuthState {
    user: User | null;
    accessToken: string | null;
    refreshToken: string | null;
    isAuthenticated: boolean;
    isLoading: boolean;
    error: string | null;

    // Actions
    login: (email: string, password: string) => Promise<void>;
    register: (email: string, password: string, fullName?: string) => Promise<void>;
    logout: () => void;
    refreshAuth: () => Promise<void>;
    clearError: () => void;
}

export const useAuthStore = create<AuthState>((set, get) => ({
    user: null,
    accessToken: null,
    refreshToken: null,
    isAuthenticated: false,
    isLoading: false,
    error: null,

    login: async (email: string, password: string) => {
        set({ isLoading: true, error: null });
        try {
            const response = await apiClient.login(email, password) as TokenResponse;
            apiClient.setAccessToken(response.access_token);

            const user = await apiClient.getCurrentUser() as User;

            set({
                user,
                accessToken: response.access_token,
                refreshToken: response.refresh_token,
                isAuthenticated: true,
                isLoading: false,
            });
        } catch (error: any) {
            set({
                error: error.message || 'Login failed',
                isLoading: false,
            });
            throw error;
        }
    },

    register: async (email: string, password: string, fullName?: string) => {
        set({ isLoading: true, error: null });
        try {
            const response = await apiClient.register(email, password, fullName) as TokenResponse;
            apiClient.setAccessToken(response.access_token);

            const user = await apiClient.getCurrentUser() as User;

            set({
                user,
                accessToken: response.access_token,
                refreshToken: response.refresh_token,
                isAuthenticated: true,
                isLoading: false,
            });
        } catch (error: any) {
            set({
                error: error.message || 'Registration failed',
                isLoading: false,
            });
            throw error;
        }
    },

    logout: () => {
        apiClient.clearAccessToken();
        set({
            user: null,
            accessToken: null,
            refreshToken: null,
            isAuthenticated: false,
            error: null,
        });
    },

    refreshAuth: async () => {
        const { refreshToken } = get();
        if (!refreshToken) {
            get().logout();
            return;
        }

        try {
            const response = await apiClient.refreshToken(refreshToken) as TokenResponse;
            apiClient.setAccessToken(response.access_token);

            set({
                accessToken: response.access_token,
                refreshToken: response.refresh_token,
            });
        } catch (error) {
            get().logout();
        }
    },

    clearError: () => set({ error: null }),
}));
