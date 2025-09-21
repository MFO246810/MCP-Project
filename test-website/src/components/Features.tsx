import React from 'react';

const featuresData = [
  {
    icon: '🚀',
    title: 'Blazing Fast',
    description: 'Built with Vite and React for near-instant load times and a smooth development experience.'
  },
  {
    icon: '📱',
    title: 'Fully Responsive',
    description: 'Looks great on all devices, from mobile phones to widescreen desktop monitors.'
  },
  {
    icon: '✨',
    title: 'Stunning Animations',
    description: 'Engaging, subtle animations that enhance user experience without being distracting.'
  },
  {
    icon: '🎨',
    title: 'Modern Design',
    description: 'A clean, modern aesthetic with a focus on readability and visual appeal.'
  }
];

const Features: React.FC = () => {
  return (
    <section id="features" className="features">
      <div className="container">
        <h3 className="section-title">Core Features</h3>
        <div className="features-grid">
          {featuresData.map((feature, index) => (
            <div className="feature-card" key={index}>
              <div className="feature-icon">{feature.icon}</div>
              <h4 className="feature-title">{feature.title}</h4>
              <p className="feature-description">{feature.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default Features;