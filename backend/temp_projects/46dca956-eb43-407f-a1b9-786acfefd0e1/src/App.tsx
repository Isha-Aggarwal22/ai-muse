import React from 'react';

const App: React.FC = () => {
  return (
    <div className="min-h-screen bg-gradient-to-r from-blue-500 to-indigo-500">
      <header className="flex justify-between items-center p-6 bg-white shadow-md rounded-b-xl">
        <h1 className="text-2xl font-bold text-gray-800">DevCo</h1>
        <nav className="space-x-4">
          <a href="#" className="text-gray-600 hover:text-gray-800">Home</a>
          <a href="#" className="text-gray-600 hover:text-gray-800">About</a>
          <a href="#" className="text-gray-600 hover:text-gray-800">Services</a>
          <a href="#" className="text-gray-600 hover:text-gray-800">Contact</a>
        </nav>
      </header>

      <section className="hero flex items-center justify-center h-screen">
        <div className="text-center text-white">
          <h2 className="text-5xl font-bold mb-4">Welcome to DevCo</h2>
          <p className="text-lg mb-6">Building software solutions for a dynamic world.</p>
          <button className="px-6 py-2 bg-white text-blue-500 font-semibold rounded-lg shadow-lg hover:bg-gray-200">
            Get Started
          </button>
        </div>
      </section>

      <section className="my-12 px-6">
        <h2 className="text-3xl font-bold text-gray-800 text-center mb-8">Our Services</h2>
        <div className="grid md:grid-cols-3 gap-6">
          <div className="bg-white shadow-lg rounded-lg p-6 hover:shadow-xl transition-shadow duration-300">
            <h3 className="text-xl font-semibold mb-4">Web Development</h3>
            <p className="text-gray-600">Creating responsive and user-friendly websites.</p>
          </div>
          <div className="bg-white shadow-lg rounded-lg p-6 hover:shadow-xl transition-shadow duration-300">
            <h3 className="text-xl font-semibold mb-4">Mobile Apps</h3>
            <p className="text-gray-600">Building cross-platform solutions for mobile devices.</p>
          </div>
          <div className="bg-white shadow-lg rounded-lg p-6 hover:shadow-xl transition-shadow duration-300">
            <h3 className="text-xl font-semibold mb-4">Cloud Solutions</h3>
            <p className="text-gray-600">Expertise in cloud architecture and deployment.</p>
          </div>
        </div>
      </section>

      <footer className="bg-white text-center p-6 shadow-md rounded-t-xl">
        <p className="text-gray-600">© 2023 DevCo - All Rights Reserved.</p>
      </footer>
    </div>
  );
};

export default App;