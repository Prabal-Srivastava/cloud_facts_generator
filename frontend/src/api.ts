import { AWSService, ProjectIdea } from './types';

// Use relative path for Vercel deployment, fallback to localhost for development
const API_BASE_URL = process.env.NODE_ENV === 'production' 
  ? '/api' 
  : 'http://localhost:5000/api';

export const api = {
  async getCategories(): Promise<string[]> {
    const response = await fetch(`${API_BASE_URL}/categories`);
    return response.json();
  },

  async getServices(category?: string): Promise<AWSService[]> {
    const url = category 
      ? `${API_BASE_URL}/services?category=${encodeURIComponent(category)}`
      : `${API_BASE_URL}/services`;
    const response = await fetch(url);
    return response.json();
  },

  async getService(serviceId: string): Promise<AWSService> {
    const response = await fetch(`${API_BASE_URL}/services/${serviceId}`);
    return response.json();
  },

  async compareServices(serviceIds: string[]): Promise<AWSService[]> {
    const response = await fetch(`${API_BASE_URL}/compare`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ service_ids: serviceIds }),
    });
    return response.json();
  },

  async getProjectIdeas(serviceIds: string[]): Promise<ProjectIdea[]> {
    const response = await fetch(`${API_BASE_URL}/project-ideas`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ service_ids: serviceIds }),
    });
    return response.json();
  },
};
