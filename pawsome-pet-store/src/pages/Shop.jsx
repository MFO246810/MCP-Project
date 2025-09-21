import React, { useState } from 'react';
import './Shop.css';

const products = [
  { id: 1, name: 'Super-Tough Bone', category: 'Toys', price: 15.99, image: 'https://placehold.co/400x400/F4A261/4A2E2A?text=Toy+1' },
  { id: 2, name: 'Organic Chicken Kibble', category: 'Food', price: 45.50, image: 'https://placehold.co/400x400/2A9D8F/FEF9F3?text=Food+1' },
  { id: 3, name: 'Squeaky Plush Squirrel', category: 'Toys', price: 12.00, image: 'https://placehold.co/400x400/F4A261/4A2E2A?text=Toy+2' },
  { id: 4, name: 'Grain-Free Salmon Bites', category: 'Food', price: 52.99, image: 'https://placehold.co/400x400/2A9D8F/FEF9F3?text=Food+2' },
  { id: 5, name: 'Interactive Puzzle Feeder', category: 'Toys', price: 22.75, image: 'https://placehold.co/400x400/F4A261/4A2E2A?text=Toy+3' },
  { id: 6, name: 'Dental Chew Sticks (20-pack)', category: 'Food', price: 18.25, image: 'https://placehold.co/400x400/2A9D8F/FEF9F3?text=Food+3' },
  { id: 7, name: 'Flying Disc Fetch Toy', category: 'Toys', price: 9.99, image: 'https://placehold.co/400x400/F4A261/4A2E2A?text=Toy+4' },
  { id: 8, name: 'Puppy Growth Formula', category: 'Food', price: 49.99, image: 'https://placehold.co/400x400/2A9D8F/FEF9F3?text=Food+4' },
  { id: 9, name: 'Cozy Calming Bed', category: 'Accessories', price: 65.00, image: 'https://placehold.co/400x400/4A2E2A/FEF9F3?text=Accessory+1' },
  { id: 10, name: 'Durable Rope Tug', category: 'Toys', price: 14.50, image: 'https://placehold.co/400x400/F4A261/4A2E2A?text=Toy+5' },
  { id: 11, name: 'Gourmet Lamb Wet Food', category: 'Food', price: 3.50, image: 'https://placehold.co/400x400/2A9D8F/FEF9F3?text=Food+5' },
  { id: 12, name: 'LED Light-Up Ball', category: 'Toys', price: 19.99, image: 'https://placehold.co/400x400/F4A261/4A2E2A?text=Toy+6' },
];

const ProductCard = ({ product }) => (
  <div className="product-card fade-in">
    <div className="product-image-container">
        <img src={product.image} alt={product.name} />
    </div>
    <div className="product-info">
        <h3>{product.name}</h3>
        <p className="product-category">{product.category}</p>
        <p className="product-price">${product.price.toFixed(2)}</p>
        <button className="add-to-cart-btn">Add to Cart</button>
    </div>
  </div>
);

const Shop = () => {
  const [filter, setFilter] = useState('All');

  const filteredProducts = filter === 'All' 
    ? products 
    : products.filter(p => p.category === filter);

  return (
    <div className="shop-page container">
      <div className="shop-header">
        <h1>Everything Your Pet Desires</h1>
        <p>Browse our curated collection of high-quality toys, food, and accessories.</p>
      </div>
      <div className="filter-bar">
        <button onClick={() => setFilter('All')} className={filter === 'All' ? 'active' : ''}>All</button>
        <button onClick={() => setFilter('Toys')} className={filter === 'Toys' ? 'active' : ''}>Toys</button>
        <button onClick={() => setFilter('Food')} className={filter === 'Food' ? 'active' : ''}>Food</button>
        <button onClick={() => setFilter('Accessories')} className={filter === 'Accessories' ? 'active' : ''}>Accessories</button>
      </div>
      <div className="product-grid">
        {filteredProducts.map(product => (
          <ProductCard key={product.id} product={product} />
        ))}
      </div>
    </div>
  );
};

export default Shop;
