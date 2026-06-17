import React from 'react';
import './TaglineSection.css';

const TaglineSection = () => {
  return (
    <div className="tagline-card">
      <div className="tagline-content">
        <h3>📈 Track. Manage. Grow.</h3>
        <p>FastAPI APP</p>
        <div className="company-badge">
          <span className="powered-by">Powered by</span>
          <span className="company-name">Telusko</span>
        </div>
      </div>
    </div>
  );
};

export default TaglineSection;
