// API Configuration for UtopiaHire
// Update this with your backend API URL

const API_CONFIG = {
	// Development server
	BASE_URL: 'http://localhost:8000',  // Your Django backend URL
	
	// Production - Update when deployed
	// BASE_URL: 'https://your-backend-url.render.com',
	
	ENDPOINTS: {
		JOBS: '/api/jobs/',
		APPLICATIONS: '/api/applications/',
		HEALTH: '/api/health',
		AUTH: '/api/auth',
		SIGNUP: '/api/auth/signup/',
		SIGNIN: '/api/auth/signin/',
		SIGNOUT: '/api/auth/signout/',
		CURRENT_USER: '/api/auth/current_user/',
		RESUME_REVIEW: '/api/resume/review/',
		RESUME_GENERATE: '/api/resume/generate/',
		INTERVIEW_QUESTIONS: '/api/resume/interview/questions/'
	}
};

// API helper functions
async function apiRequest(endpoint, options = {}) {
	const url = `${API_CONFIG.BASE_URL}${endpoint}`;
	
	const defaultOptions = {
		credentials: 'include', // Include cookies for session auth
		headers: {
			'Content-Type': 'application/json',
			...options.headers
		}
	};

	try {
		const response = await fetch(url, { ...defaultOptions, ...options });
		
		if (!response.ok) {
			throw new Error(`API Error: ${response.status}`);
		}
		
		return await response.json();
	} catch (error) {
		console.error('API Request Failed:', error);
		throw error;
	}
}

// Jobs API
const JobsAPI = {
	getAll: async (filters = {}) => {
		const params = new URLSearchParams();
		if (filters.search) params.append('search', filters.search);
		if (filters.location) params.append('location', filters.location);
		if (filters.type) params.append('type', filters.type);
		if (filters.limit) params.append('limit', filters.limit);
		if (filters.offset) params.append('offset', filters.offset);
		
		const queryString = params.toString();
		const endpoint = `${API_CONFIG.ENDPOINTS.JOBS}${queryString ? `?${queryString}` : ''}`;
		
		return apiRequest(endpoint);
	},
	
	getById: async (id) => {
		return apiRequest(`${API_CONFIG.ENDPOINTS.JOBS}${id}/`);
	},
	
	create: async (jobData) => {
		return apiRequest(API_CONFIG.ENDPOINTS.JOBS, {
			method: 'POST',
			body: JSON.stringify(jobData)
		});
	},
	
	update: async (id, jobData) => {
		return apiRequest(`${API_CONFIG.ENDPOINTS.JOBS}${id}/`, {
			method: 'PUT',
			body: JSON.stringify(jobData)
		});
	},
	
	delete: async (id) => {
		return apiRequest(`${API_CONFIG.ENDPOINTS.JOBS}${id}/`, {
			method: 'DELETE'
		});
	}
};

// Applications API
const ApplicationsAPI = {
	getAll: async () => {
		return apiRequest(API_CONFIG.ENDPOINTS.APPLICATIONS);
	},
	
	getById: async (id) => {
		return apiRequest(`${API_CONFIG.ENDPOINTS.APPLICATIONS}${id}/`);
	},
	
	submit: async (applicationData) => {
		return apiRequest(API_CONFIG.ENDPOINTS.APPLICATIONS, {
			method: 'POST',
			body: JSON.stringify(applicationData)
		});
	},
	
	update: async (id, status) => {
		return apiRequest(`${API_CONFIG.ENDPOINTS.APPLICATIONS}${id}/`, {
			method: 'PATCH',
			body: JSON.stringify({ status })
		});
	},
	
	delete: async (id) => {
		return apiRequest(`${API_CONFIG.ENDPOINTS.APPLICATIONS}${id}/`, {
			method: 'DELETE'
		});
	}
};

// Health check
const HealthAPI = {
	check: async () => {
		return apiRequest(API_CONFIG.ENDPOINTS.HEALTH);
	}
};

// Auth API
const AuthAPI = {
	signup: async (userData) => {
		return apiRequest(API_CONFIG.ENDPOINTS.SIGNUP, {
			method: 'POST',
			body: JSON.stringify(userData)
		});
	},
	
	signin: async (credentials) => {
		return apiRequest(API_CONFIG.ENDPOINTS.SIGNIN, {
			method: 'POST',
			body: JSON.stringify(credentials)
		});
	},
	
	signout: async () => {
		return apiRequest(API_CONFIG.ENDPOINTS.SIGNOUT, {
			method: 'POST'
		});
	},
	
	getCurrentUser: async () => {
		return apiRequest(API_CONFIG.ENDPOINTS.CURRENT_USER);
	}
};

// Expose to global scope
window.API_CONFIG = API_CONFIG;
window.JobsAPI = JobsAPI;
window.ApplicationsAPI = ApplicationsAPI;
window.HealthAPI = HealthAPI;
window.AuthAPI = AuthAPI;
