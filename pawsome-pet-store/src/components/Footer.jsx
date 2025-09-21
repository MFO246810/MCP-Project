import React from 'react';
import { FaFacebook, FaInstagram, FaTwitter, FaPaw } from 'react-icons/fa';
import './Footer.css';

const Footer = () => {
  return (
    <footer className="main-footer">
      <div className="container footer-container">
        <div className="footer-about">
          <h3><FaPaw/> Pawsome Store</h3>
          <p>Your one-stop shop for premium pet supplies. We believe every pet deserves the best.</p>
        </div>
        <div className="footer-links">
          <h4>Quick Links</h4>
          <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/shop">Shop</a></li>
            <li><a href="/shelters">Shelters</a></li>
            <li><a href="/about">About Us</a></li>
          </ul>
        </div>
        <div className="footer-social">
          <h4>Follow Us</h4>
          <div className="social-icons">
            <a href="#"><FaFacebook /></a>
            <a href="#"><FaInstagram /></a>
            <a href="#"><FaTwitter /></a>
          </div>
        </div>
      </div>
      <div className="footer-bottom">
        <p>&copy; 2024 Pawsome Store. All Rights Reserved. Made with ❤️ for our furry friends.</p>
      </div>
    </footer>
  );
};

export default Footer;
