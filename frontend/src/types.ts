export interface AWSService {
  id: string;
  name: string;
  category: string;
  description: string;
  key_features: string[];
  pricing_notes: string;
  use_cases: string[];
}

export interface ProjectIdea {
  title: string;
  services: string[];
  description: string;
  architecture: string;
  match_score?: number;
  services_matched?: string[];
}
