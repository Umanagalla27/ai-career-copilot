import React from 'react';

export default function Login() {
  return (
    <div className="container">
      <div className="glass-card" style={{ maxWidth: '400px', margin: '4rem auto' }}>
        <h2>Login</h2>
        <input type="email" placeholder="Email" style={{ padding: '0.8rem', borderRadius: '0.5rem', width: '100%', margin: '1rem 0' }} />
        <input type="password" placeholder="Password" style={{ padding: '0.8rem', borderRadius: '0.5rem', width: '100%', margin: '1rem 0' }} />
        <button style={{ width: '100%' }}>Login</button>
      </div>
    </div>
  );
}
