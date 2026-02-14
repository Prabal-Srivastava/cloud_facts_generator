import { AWSService } from './types';

interface ServiceCardProps {
  service: AWSService;
  isSelected: boolean;
  onToggleSelect: (serviceId: string) => void;
}

export function ServiceCard({ service, isSelected, onToggleSelect }: ServiceCardProps) {
  return (
    <div className={`service-card ${isSelected ? 'selected' : ''}`}>
      <div className="service-card-header">
        <h3>{service.name}</h3>
        <label className="checkbox-container">
          <input
            type="checkbox"
            checked={isSelected}
            onChange={() => onToggleSelect(service.id)}
          />
          <span>Select</span>
        </label>
      </div>
      <p className="service-category">{service.category}</p>
      <p className="service-description">{service.description}</p>
      
      <div className="service-details">
        <div className="detail-section">
          <h4>Key Features</h4>
          <ul>
            {service.key_features.slice(0, 3).map((feature, idx) => (
              <li key={idx}>{feature}</li>
            ))}
          </ul>
        </div>
        
        <div className="detail-section">
          <h4>Use Cases</h4>
          <ul>
            {service.use_cases.map((useCase, idx) => (
              <li key={idx}>{useCase}</li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}
