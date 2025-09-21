import React from 'react';
import './Shelters.css';

const shelters = [
  { name: 'Happy Tails Rescue', location: 'Metropolis, USA', link: '#' },
  { name: 'The Furry Friends Foundation', location: 'Star City, USA', link: '#' },
  { name: 'Forever Home Sanctuary', location: 'Gotham, USA', link: '#' },
  { name: 'Paws & Claws Adoption Center', location: 'Central City, USA', link: '#' },
  { name: 'Second Chance Animal Haven', location: 'Coast City, USA', link: '#' },
];

const Shelters = () => {
  return (
    <div className="shelters-page container">
      <div className="shelters-header">
        <h1>Give a Pet a Forever Home</h1>
        <p>We proudly partner with and support these incredible organizations. Consider adopting or donating today.</p>
      </div>
      <div className="shelters-list">
        {shelters.map((shelter, index) => (
          <div key={index} className="shelter-card fade-in" style={{ animationDelay: `${index * 0.1}s` }}>
            <div className="shelter-icon">
                <img src={`https://placehold.co/100x100/4A2E2A/FEF9F3?text=${shelter.name.charAt(0)}`} alt="Shelter Icon" />
            </div>
            <div className="shelter-info">
                <h3>{shelter.name}</h3>
                <p>{shelter.location}</p>
            </div>
            <a href={shelter.link} target="_blank" rel="noopener noreferrer" className="visit-shelter-btn">Visit Site</a>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Shelters;
