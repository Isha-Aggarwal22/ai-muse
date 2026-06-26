import React from 'react';

const App = () => {
  return (
    <div className="flex flex-col min-h-screen bg-gray-100">
      <header className="bg-green-600 text-white p-6">
        <h1 className="text-3xl font-bold">Food Delivery App</h1>
        <p className="mt-2 text-lg">Delicious meals delivered to your door</p>
      </header>
      <main className="flex-grow flex flex-col items-center justify-center p-6">
        <h2 className="text-2xl font-semibold mb-4">Welcome to Your Favorite Meals</h2>
        <p className="mb-6 text-center">
          Experience the convenience of ordering food from your favorite restaurants and get it delivered to your doorstep fast and fresh.
        </p>
        <button className="bg-green-600 text-white py-2 px-4 rounded-lg shadow hover:bg-green-700 transition duration-300">
          Order Now
        </button>
      </main>
      <footer className="bg-gray-800 text-white p-4 text-center">
        <p>© 2023 Food Delivery App. All Rights Reserved.</p>
      </footer>
    </div>
  );
};

export default App;