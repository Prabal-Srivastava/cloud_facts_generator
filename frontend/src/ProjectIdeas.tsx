import { ProjectIdea } from './types';

interface ProjectIdeasProps {
  ideas: ProjectIdea[];
}

export function ProjectIdeas({ ideas }: ProjectIdeasProps) {
  if (ideas.length === 0) {
    return null;
  }

  return (
    <div className="project-ideas-section">
      <h2>💡 Project Ideas Based on Your Selection</h2>
      <p className="ideas-subtitle">
        Here are some project architectures you can build using the services you've selected:
      </p>
      
      <div className="project-ideas-grid">
        {ideas.map((idea, idx) => (
          <div key={idx} className="project-idea-card">
            <div className="idea-header">
              <h3>{idea.title}</h3>
              {idea.match_score && (
                <span className="match-badge">
                  {idea.match_score} service{idea.match_score > 1 ? 's' : ''} match
                </span>
              )}
            </div>
            
            <p className="idea-description">{idea.description}</p>
            
            <div className="idea-architecture">
              <h4>Architecture Overview</h4>
              <p>{idea.architecture}</p>
            </div>
            
            <div className="idea-services">
              <h4>Required Services</h4>
              <div className="service-tags">
                {idea.services.map((service, serviceIdx) => (
                  <span 
                    key={serviceIdx} 
                    className={`service-tag ${idea.services_matched?.includes(service) ? 'matched' : ''}`}
                  >
                    {service}
                  </span>
                ))}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
