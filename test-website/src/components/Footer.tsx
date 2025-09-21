import React from 'react';

const Footer: React.FC = () => {
  return (
    <footer className="footer">
      <div className="container">
        <p>&copy; {new Date().getFullYear()} Text-to-Website. All rights reserved.</p>
        <p>Generated with pride.</p>
      </div>
    </footer>
  );
};

export default Footer;