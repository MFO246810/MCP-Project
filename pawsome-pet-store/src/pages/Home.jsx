import React from 'react';
import { Link } from 'react-router-dom';
import './Home.css';

const Home = () => {
  return (
    <div className="home-page">
      <section className="hero-section">
        <div className="hero-content">
          <h1 className="fade-in">For the Love of Pets</h1>
          <p className="fade-in" style={{animationDelay: '0.2s'}}>Quality toys, nutritious food, and endless joy for your best friend.</p>
          <Link to="/shop" className="cta-button fade-in" style={{animationDelay: '0.4s'}}>Shop Now</Link>
        </div>
      </section>

      <section className="featured-products container fade-in">
        <h2>Our Most Pawsome Products</h2>
        <div className="product-grid-home">
          {/* Placeholder for 3 featured products */}
          <div className="product-card-home">
            <img src="https://placehold.co/400x400/F4A261/4A2E2A?text=Tough+Chew+Toy" alt="Toy" />
            <h3>Tough Chew Toy</h3>
            <p>Built to last, even for the strongest chewers.</p>
          </div>
          <div className="product-card-home">
            <img src="https://placehold.co/400x400/2A9D8F/FEF9F3?text=Organic+Kibble" alt="Food" />
            <h3>Organic Kibble</h3>
            <p>Wholesome nutrition for a healthy, happy pet.</p>
          </div>
          <div className="product-card-home">
            <img src="https://placehold.co/400x400/4A2E2A/FEF9F3?text=Plush+Pal" alt="Plush Toy" />
            <h3>Cuddly Plush Pal</h3>
            <p>The perfect companion for nap time.</p>
          </div>
        </div>
        <div className="see-more-link">
            <Link to="/shop" className="cta-button-secondary">Explore All Products</Link>
        </div>
      </section>

      <section className="mission-section fade-in">
          <div className="container mission-content">
              <div className="mission-text">
                  <h2>Our Promise to Paws</h2>
                  <p>At Pawsome Store, we're more than just a pet supply shop. We are a community of animal lovers dedicated to improving the lives of pets everywhere. A portion of every sale goes directly to local animal shelters, helping to provide food, care, and a chance at a forever home for animals in need.</p>
                  <Link to="/shelters" className="cta-button">Support a Shelter</Link>
              </div>
              <div className="mission-image">
                <img src="https://placehold.co/600x450/F4A261/4A2E2A?text=Happy+Dog" alt="Happy dog" />
              </div>
          </div>
      </section>
    </div>
  );
};

export default Home;
