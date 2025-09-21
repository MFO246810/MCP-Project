import React from 'react';

const About: React.FC = () => {
  return (
    <section id="about" className="about">
      <div className="container">
        <h3 className="section-title">About This Project</h3>
        <div className="about-content">
          <p>This website is a demonstration of the capabilities of Text-to-Website, the world's first one-click utility for creating the websites of users' dreams. Our mission is to transform simple text prompts into visually stunning, fully functional, and high-quality web experiences. We believe that everyone should have the power to bring their digital visions to life, without needing to write a single line of code.</p>
          <p>The site you are currently viewing was generated from a simple "Test" prompt. It showcases a modern, responsive design built with React and Vite, featuring smooth animations, a clean layout, and carefully curated content. Every component, from the navigation header to the image gallery, has been meticulously crafted to provide an engaging user experience. Explore the features below to see what makes our generated websites stand out.</p>
        </div>
      </div>
    </section>
  );
};

export default About;