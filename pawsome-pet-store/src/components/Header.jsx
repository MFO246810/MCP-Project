import React, { useState, useEffect } from 'react';
import { NavLink } from 'react-router-dom';
import { FaShoppingCart, FaPaw } from 'react-icons/fa';
import './Header.css';

const Header = () => {
  const [isScrolled, setIsScrolled] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      setIsScrolled(window.scrollY > 10);
    };
    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <header className={`main-header ${isScrolled ? 'scrolled' : ''}`}>
      <div className="container header-container">
        <NavLink to="/" className="logo">
          <FaPaw />
          Pawsome Store
        </NavLink>
        <nav>
          <NavLink to="/">Home</NavLink>
          <NavLink to="/shop">Shop</NavLink>
          <NavLink to="/shelters">Find a Shelter</NavLink>
          <NavLink to="/about">About Us</NavLink>
        </nav>
        <div className="header-actions">
          <FaShoppingCart className="cart-icon" />
        </div>
      </div>
    </header>
  );
};

export default Header;
