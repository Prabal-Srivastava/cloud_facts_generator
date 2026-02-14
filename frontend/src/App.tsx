import { useState, useEffect } from 'react';
import { AWSService, ProjectIdea } from './types';
import { api } from './api';
import { ServiceCard } from './ServiceCard';
import { ComparisonView } from './ComparisonView';
import { ProjectIdeas } from './ProjectIdeas';
import './App.css';

function App() {
  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCategory, setSelectedCategory] = useState<string>('');
  const [services, setServices] = useState<AWSService[]>([]);
  const [selectedServices, setSelectedServices] = useState<Set<string>>(new Set());
  const [comparisonServices, setComparisonServices] = useState<AWSService[]>([]);
  const [projectIdeas, setProjectIdeas] = useState<ProjectIdea[]>([]);
  const [showComparison, setShowComparison] = useState(false);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadCategories();
    loadServices();
  }, []);

  useEffect(() => {
    if (selectedCategory) {
      loadServices(selectedCategory);
    } else {
      loadServices();
    }
  }, [selectedCategory]);

  useEffect(() => {
    if (selectedServices.size >= 2) {
      loadProjectIdeas();
    } else {
      setProjectIdeas([]);
    }
  }, [selectedServices]);

  const loadCategories = async () => {
    try {
      const data = await api.getCategories();
      setCategories(data);
    } catch (error) {
      console.error('Error loading categories:', error);
    }
  };

  const loadServices = async (category?: string) => {
    try {
      setLoading(true);
      const data = await api.getServices(category);
      setServices(data);
    } catch (error) {
      console.error('Error loading services:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadProjectIdeas = async () => {
    try {
      const serviceIds = Array.from(selectedServices);
      const ideas = await api.getProjectIdeas(serviceIds);
      setProjectIdeas(ideas);
    } catch (error) {
      console.error('Error loading project ideas:', error);
    }
  };

  const handleToggleSelect = (serviceId: string) => {
    const newSelected = new Set(selectedServices);
    if (newSelected.has(serviceId)) {
      newSelected.delete(serviceId);
    } else {
      newSelected.add(serviceId);
    }
    setSelectedServices(newSelected);
  };

  const handleCompare = async () => {
    if (selectedServices.size < 2) {
      alert('Please select at least 2 services to compare');
      return;
    }
    try {
      const serviceIds = Array.from(selectedServices);
      const data = await api.compareServices(serviceIds);
      setComparisonServices(data);
      setShowComparison(true);
    } catch (error) {
      console.error('Error comparing services:', error);
    }
  };

  const handleClearSelection = () => {
    setSelectedServices(new Set());
    setProjectIdeas([]);
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>☁️ AWS Service Comparator</h1>
        <p>Compare AWS services and discover project ideas</p>
      </header>

      <div className="controls">
        <div className="filter-section">
          <label htmlFor="category-select">Filter by Category:</label>
          <select
            id="category-select"
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="category-select"
          >
            <option value="">All Categories</option>
            {categories.map((category) => (
              <option key={category} value={category}>
                {category}
              </option>
            ))}
          </select>
        </div>

        <div className="action-section">
          <div className="selection-info">
            <span className="selection-count">
              {selectedServices.size} service{selectedServices.size !== 1 ? 's' : ''} selected
            </span>
          </div>
          <div className="action-buttons">
            <button
              onClick={handleCompare}
              disabled={selectedServices.size < 2}
              className="compare-button"
            >
              Compare Services
            </button>
            <button
              onClick={handleClearSelection}
              disabled={selectedServices.size === 0}
              className="clear-button"
            >
              Clear Selection
            </button>
          </div>
        </div>
      </div>

      {loading ? (
        <div className="loading">Loading services...</div>
      ) : (
        <>
          <div className="services-grid">
            {services.map((service) => (
              <ServiceCard
                key={service.id}
                service={service}
                isSelected={selectedServices.has(service.id)}
                onToggleSelect={handleToggleSelect}
              />
            ))}
          </div>

          {projectIdeas.length > 0 && (
            <ProjectIdeas ideas={projectIdeas} />
          )}
        </>
      )}

      {showComparison && (
        <ComparisonView
          services={comparisonServices}
          onClose={() => setShowComparison(false)}
        />
      )}
    </div>
  );
}

export default App;
