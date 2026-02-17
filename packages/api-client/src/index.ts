/**
 * API Client for Amicable Backend
 */

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api/v1';

export class ApiClient {
    private baseUrl: string;
    private accessToken: string | null = null;

    constructor(baseUrl: string = API_BASE_URL) {
        this.baseUrl = baseUrl;
    }

    setAccessToken(token: string) {
        this.accessToken = token;
    }

    clearAccessToken() {
        this.accessToken = null;
    }

    private async request<T>(
        endpoint: string,
        options: RequestInit = {}
    ): Promise<T> {
        const headers: HeadersInit = {
            'Content-Type': 'application/json',
            ...options.headers,
        };

        if (this.accessToken) {
            headers['Authorization'] = `Bearer ${this.accessToken}`;
        }

        const response = await fetch(`${this.baseUrl}${endpoint}`, {
            ...options,
            headers,
        });

        if (!response.ok) {
            const error = await response.json().catch(() => ({ detail: 'Unknown error' }));
            throw new Error(error.detail || `HTTP ${response.status}`);
        }

        return response.json();
    }

    // Auth endpoints
    async register(email: string, password: string, fullName?: string) {
        return this.request('/auth/register', {
            method: 'POST',
            body: JSON.stringify({ email, password, full_name: fullName }),
        });
    }

    async login(email: string, password: string) {
        return this.request('/auth/login', {
            method: 'POST',
            body: JSON.stringify({ email, password }),
        });
    }

    async refreshToken(refreshToken: string) {
        return this.request('/auth/refresh', {
            method: 'POST',
            body: JSON.stringify({ refresh_token: refreshToken }),
        });
    }

    async getCurrentUser() {
        return this.request('/auth/me');
    }

    // Session endpoints
    async createSession(story: string) {
        return this.request('/sessions', {
            method: 'POST',
            body: JSON.stringify({ story }),
        });
    }

    async joinSession(inviteCode: string, story: string) {
        return this.request('/sessions/join', {
            method: 'POST',
            body: JSON.stringify({ invite_code: inviteCode, story }),
        });
    }

    async getSessions() {
        return this.request('/sessions');
    }

    async getSession(sessionId: string) {
        return this.request(`/sessions/${sessionId}`);
    }

    // WebSocket connection
    createWebSocket(sessionId: string, token: string): WebSocket {
        const wsUrl = this.baseUrl.replace('http', 'ws');
        return new WebSocket(`${wsUrl}/sessions/${sessionId}/ws?token=${token}`);
    }
}

export const apiClient = new ApiClient();
