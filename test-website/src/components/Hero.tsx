import React from 'react';

const Hero: React.FC = () => {
  return (
    <section id="hero" className="hero">
      <div className="hero-overlay"></div>
      <div className="container">
        <h2 className="hero-title">Welcome to Your Dream Website</h2>
        <p className="hero-subtitle">Crafted with precision by Text-to-Website.</p>
        <a href="#features" className="cta-button">Discover More</a>
      </div>
    </section>
  );
};

export default Hero;