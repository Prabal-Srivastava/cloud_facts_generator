import { AWSService } from './types';

interface ComparisonViewProps {
  services: AWSService[];
  onClose: () => void;
}

export function ComparisonView({ services, onClose }: ComparisonViewProps) {
  if (services.length === 0) {
    return null;
  }

  return (
    <div className="comparison-overlay">
      <div className="comparison-container">
        <div className="comparison-header">
          <h2>Service Comparison</h2>
          <button onClick={onClose} className="close-button">×</button>
        </div>
        
        <div className="comparison-grid">
          {services.map((service) => (
            <div key={service.id} className="comparison-column">
              <div className="comparison-service-header">
                <h3>{service.name}</h3>
                <span className="comparison-category">{service.category}</span>
              </div>
              
              <div className="comparison-section">
                <h4>Description</h4>
                <p>{service.description}</p>
              </div>
              
              <div className="comparison-section">
                <h4>Key Features</h4>
                <ul>
                  {service.key_features.map((feature, idx) => (
                    <li key={idx}>{feature}</li>
                  ))}
                </ul>
              </div>
              
              <div className="comparison-section">
                <h4>Pricing</h4>
                <p className="pricing-text">{service.pricing_notes}</p>
              </div>
              
              <div className="comparison-section">
                <h4>Use Cases</h4>
                <ul>
                  {service.use_cases.map((useCase, idx) => (
                    <li key={idx}>{useCase}</li>
                  ))}
                </ul>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
