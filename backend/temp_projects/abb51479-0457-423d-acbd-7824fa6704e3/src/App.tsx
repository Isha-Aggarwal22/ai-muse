import React from 'react';

const App: React.FC = () => {
  return (
    <div className="relative min-h-screen bg-black text-white">
      {/* Background Image with Overlay */}
      <div
        className="absolute inset-0 bg-cover bg-center"
        style={{
          backgroundImage: "url('https://assets.nflxext.com/ffe/siteui/vlv3/dace47b4-ad0f-4568-85cb-ad8a3dce4bf4/0a7e6d1f-6a75-4d08-a006-25f05470d032/CA-en-20231023-popsignuptwoweeks-perspective_alpha_website_large.jpg')",
        }}
      >
        <div className="absolute inset-0 bg-black opacity-70"></div>
      </div>

      {/* Header */}
      <header className="relative z-20 flex justify-between items-center p-4 md:p-6 lg:p-8">
        <div className="text-red-600 text-3xl md:text-4xl font-bold">NETFLIX</div>
        <button className="bg-red-600 hover:bg-red-700 text-white font-semibold px-4 py-2 rounded text-sm md:text-base">
          Sign In
        </button>
      </header>

      {/* Hero Content */}
      <main className="relative z-10 flex flex-col items-center justify-center min-h-screen text-center px-4 pb-20">
        <h1 className="text-3xl md:text-5xl lg:text-6xl font-extrabold leading-tight max-w-4xl">
          Unlimited movies, TV shows, and more.
        </h1>
        <h2 className="text-lg md:text-2xl lg:text-3xl mt-4 md:mt-6 font-normal">
          Watch anywhere. Cancel anytime.
        </h2>
        <p className="text-base md:text-xl lg:text-xl mt-6 md:mt-8 max-w-2xl">
          Ready to watch? Enter your email to create or restart your membership.
        </p>
        <div className="flex flex-col md:flex-row gap-4 mt-6 md:mt-8 w-full max-w-xl px-4 md:px-0">
          <input
            type="email"
            placeholder="Email address"
            className="flex-grow p-4 bg-gray-900 border border-gray-700 rounded text-white focus:outline-none focus:ring-2 focus:ring-blue-500 text-base md:text-lg"
          />
          <button className="bg-red-600 hover:bg-red-700 text-white font-bold text-xl md:text-2xl px-6 py-4 rounded whitespace-nowrap">
            Get Started &gt;
          </button>
        </div>
      </main>

      {/* A very basic footer example */}
      <footer className="relative z-10 py-8 px-4 text-center text-gray-400 text-sm">
        <p>Questions? Call 1-844-505-2993</p>
      </footer>
    </div>
  );
};

export default App;