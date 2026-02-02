// API Configuration
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001';

// Request interceptor
const fetchWithErrorHandling = async (url, options = {}) => {
  try {
    const response = await fetch(url, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || `HTTP ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('API Error:', error);
    throw error;
  }
};

// API Methods
export const api = {
  // Health check
  health: async () => {
    return fetchWithErrorHandling(`${API_BASE_URL}/api/health`);
  },

  // Send medical query
  query: async (query) => {
    return fetchWithErrorHandling(`${API_BASE_URL}/api/query`, {
      method: 'POST',
      body: JSON.stringify({ query }),
    });
  },

  // Get agent status
  getAgents: async () => {
    return fetchWithErrorHandling(`${API_BASE_URL}/api/agents`);
  },

  // Get trust report
  getTrustReport: async () => {
    return fetchWithErrorHandling(`${API_BASE_URL}/api/trust-report`);
  },
};

export default api;
