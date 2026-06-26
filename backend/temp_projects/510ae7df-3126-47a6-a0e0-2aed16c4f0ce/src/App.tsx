import React from 'react';

function App() {
  return (
    <div className="min-h-screen bg-gray-50 text-gray-900 antialiased font-sans">
      {/* Navbar */}
      <nav className="fixed top-0 left-0 right-0 z-50 bg-white bg-opacity-90 backdrop-blur-sm shadow-sm py-4 px-4 md:px-8">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          {/* Logo */}
          <a href="#" className="flex-shrink-0">
            <span className="font-extrabold text-2xl bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600">
              CognitoAI
            </span>
          </a>

          {/* CTA Button */}
          <div>
            <a
              href="#"
              className="inline-flex items-center justify-center rounded-full bg-gradient-to-r from-blue-600 to-purple-600 px-6 py-2.5 text-base font-semibold text-white shadow-lg hover:from-blue-700 hover:to-purple-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-purple-500 transition-all duration-300"
            >
              Get Started
            </a>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative isolate overflow-hidden bg-gradient-to-br from-blue-50 to-purple-50 pt-32 pb-24 sm:py-40">
        <div className="absolute inset-x-0 -top-40 -z-10 transform-gpu overflow-hidden blur-3xl sm:-top-80" aria-hidden="true">
          <div
            className="relative left-[calc(50%-11rem)] aspect-[1155/678] w-[36.125rem] -translate-x-1/2 rotate-[30deg] bg-gradient-to-tr from-[#ff80b5] to-[#9089fc] opacity-30 sm:left-[calc(50%-30rem)] sm:w-[72.1875rem]"
            style={{
              clipPath:
                'polygon(74.1% 44.1%, 100% 61.6%, 97.5% 26.9%, 85.5% 0.1%, 80.7% 2%, 72.5% 32.5%, 60.2% 62.4%, 52.4% 68.1%, 47.5% 58.3%, 45.2% 34.5%, 27.5% 76.7%, 0.1% 64.9%, 17.9% 100%, 27.6% 76.8%, 76.1% 97.7%, 74.1% 44.1%)',
            }}
          />
        </div>

        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
          <h1 className="text-5xl md:text-6xl lg:text-7xl font-extrabold tracking-tight leading-tight text-gray-900 bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600">
            Unlock the Future with Intelligent AI Solutions
          </h1>
          <p className="mt-6 text-xl md:text-2xl text-gray-700 max-w-3xl mx-auto">
            Leverage cutting-edge artificial intelligence to revolutionize your business, streamline operations, and drive unprecedented growth.
          </p>
          <div className="mt-10 flex flex-col sm:flex-row items-center justify-center gap-x-6 gap-y-4">
            <a
              href="#"
              className="inline-flex items-center justify-center rounded-full bg-gradient-to-r from-blue-600 to-purple-600 px-8 py-3 text-lg font-semibold text-white shadow-xl hover:from-blue-700 hover:to-purple-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-purple-500 transition-all duration-300 transform hover:-translate-y-1"
            >
              Discover Solutions
            </a>
            <a
              href="#"
              className="inline-flex items-center justify-center rounded-full bg-white px-8 py-3 text-lg font-semibold text-gray-900 shadow-xl ring-1 ring-inset ring-gray-300 hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-gray-400 transition-all duration-300 transform hover:-translate-y-1"
            >
              Learn More <span aria-hidden="true">→</span>
            </a>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="py-24 sm:py-32 bg-white" id="features">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h2 className="text-base font-semibold leading-7 text-purple-600">Our Capabilities</h2>
            <p className="mt-2 text-4xl font-extrabold text-gray-900 tracking-tight sm:text-5xl bg-clip-text text-transparent bg-gradient-to-r from-blue-600 to-purple-600">
              Transforming Ideas into Intelligent Reality
            </p>
            <p className="mt-6 max-w-2xl mx-auto text-xl text-gray-600">
              We empower businesses with AI-driven products and services designed for efficiency, innovation, and unparalleled performance.
            </p>
          </div>

          <div className="mt-16 grid grid-cols-1 gap-8 md:grid-cols-2 lg:grid-cols-3">
            {/* Feature Card 1 */}
            <div className="group rounded-3xl bg-white p-8 shadow-xl ring-1 ring-gray-900/5 hover:shadow-2xl hover:ring-purple-200 transition-all duration-300 transform hover:-translate-y-2">
              <div className="flex h-16 w-16 items-center justify-center rounded-full bg-gradient-to-br from-blue-100 to-purple-100 text-blue-600 group-hover:text-purple-700 transition-colors duration-300">
                <span className="text-3xl font-bold">🧠</span> {/* Placeholder icon */}
              </div>
              <h3 className="mt-6 text-xl font-semibold text-gray-900 group-hover:text-purple-700 transition-colors duration-300">
                Advanced NLP
              </h3>
              <p className="mt-4 text-base text-gray-600">
                Process and understand human language with unparalleled accuracy, enabling intelligent chatbots and content analysis.
              </p>
            </div>

            {/* Feature Card 2 */}
            <div className="group rounded-3xl bg-white p-8 shadow-xl ring-1 ring-gray-900/5 hover:shadow-2xl hover:ring-blue-200 transition-all duration-300 transform hover:-translate-y-2">
              <div className="flex h-16 w-16 items-center justify-center rounded-full bg-gradient-to-br from-purple-100 to-blue-100 text-purple-600 group-hover:text-blue-700 transition-colors duration-300">
                <span className="text-3xl font-bold">👁️</span> {/* Placeholder icon */}
              </div>
              <h3 className="mt-6 text-xl font-semibold text-gray-900 group-hover:text-blue-700 transition-colors duration-300">
                Computer Vision
              </h3>
              <p className="mt-4 text-base text-gray-600">
                Empower your systems to see and interpret the visual world, from object recognition to facial analysis.
              </p>
            </div>

            {/* Feature Card 3 */}
            <div className="group rounded-3xl bg-white p-8 shadow-xl ring-1 ring-gray-900/5 hover:shadow-2xl hover:ring-purple-200 transition-all duration-300 transform hover:-translate-y-2">
              <div className="flex h-16 w-16 items-center justify-center rounded-full bg-gradient-to-br from-blue-100 to-purple-100 text-blue-600 group-hover:text-purple-700 transition-colors duration-300">
                <span className="text-3xl font-bold">🤖</span> {/* Placeholder icon */}
              </div>
              <h3 className="mt-6 text-xl font-semibold text-gray-900 group-hover:text-purple-700 transition-colors duration-300">
                Predictive Analytics
              </h3>
              <p className="mt-4 text-base text-gray-600">
                Anticipate market trends, customer behavior, and operational needs with high-fidelity predictive models.
              </p>
            </div>

            {/* Feature Card 4 */}
            <div className="group rounded-3xl bg-white p-8 shadow-xl ring-1 ring-gray-900/5 hover:shadow-2xl hover:ring-blue-200 transition-all duration-300 transform hover:-translate-y-2">
              <div className="flex h-16 w-16 items-center justify-center rounded-full bg-gradient-to-br from-purple-100 to-blue-100 text-purple-600 group-hover:text-blue-700 transition-colors duration-300">
                <span className="text-3xl font-bold">📊</span> {/* Placeholder icon */}
              </div>
              <h3 className="mt-6 text-xl font-semibold text-gray-900 group-hover:text-blue-700 transition-colors duration-300">
                Data Intelligence
              </h3>
              <p className="mt-4 text-base text-gray-600">
                Extract actionable insights from vast datasets, transforming raw data into strategic business advantage.
              </p>
            </div>

            {/* Feature Card 5 */}
            <div className="group rounded-3xl bg-white p-8 shadow-xl ring-1 ring-gray-900/5 hover:shadow-2xl hover:ring-purple-200 transition-all duration-300 transform hover:-translate-y-2">
              <div className="flex h-16 w-16 items-center justify-center rounded-full bg-gradient-to-br from-blue-100 to-purple-100 text-blue-600 group-hover:text-purple-700 transition-colors duration-300">
                <span className="text-3xl font-bold">💡</span> {/* Placeholder icon */}
              </div>
              <h3 className="mt-6 text-xl font-semibold text-gray-900 group-hover:text-purple-700 transition-colors duration-300">
                Generative AI
              </h3>
              <p className="mt-4 text-base text-gray-600">
                Automate content creation, design, and innovative solutions with state-of-the-art generative models.
              </p>
            </div>

            {/* Feature Card 6 */}
            <div className="group rounded-3xl bg-white p-8 shadow-xl ring-1 ring-gray-900/5 hover:shadow-2xl hover:ring-blue-200 transition-all duration-300 transform hover:-translate-y-2">
              <div className="flex h-16 w-16 items-center justify-center rounded-full bg-gradient-to-br from-purple-100 to-blue-100 text-purple-600 group-hover:text-blue-700 transition-colors duration-300">
                <span className="text-3xl font-bold">⚙️</span> {/* Placeholder icon */}
              </div>
              <h3 className="mt-6 text-xl font-semibold text-gray-900 group-hover:text-blue-700 transition-colors duration-300">
                AI Integration
              </h3>
              <p className="mt-4 text-base text-gray-600">
                Seamlessly integrate AI capabilities into your existing platforms and workflows for enhanced efficiency.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Call to Action Section */}
      <section className="relative isolate overflow-hidden bg-gradient-to-br from-blue-600 to-purple-600 py-24 sm:py-32 text-center">
        <div className="absolute inset-x-0 -top-40 -z-10 transform-gpu overflow-hidden blur-3xl sm:-top-80" aria-hidden="true">
          <div
            className="relative left-[calc(50%-11rem)] aspect-[1155/678] w-[36.125rem] -translate-x-1/2 rotate-[30deg] bg-gradient-to-tr from-[#ff80b5] to-[#9089fc] opacity-30 sm:left-[calc(50%-30rem)] sm:w-[72.1875rem]"
            style={{
              clipPath:
                'polygon(74.1% 44.1%, 100% 61.6%, 97.5% 26.9%, 85.5% 0.1%, 80.7% 2%, 72.5% 32.5%, 60.2% 62.4%, 52.4% 68.1%, 47.5% 58.3%, 45.2% 34.5%, 27.5% 76.7%, 0.1% 64.9%, 17.9% 100%, 27.6% 76.8%, 76.1% 97.7%, 74.1% 44.1%)',
            }}
          />
        </div>
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10">
          <h2 className="text-4xl sm:text-5xl font-extrabold text-white leading-tight">
            Ready to Transform Your Business with AI?
          </h2>
          <p className="mt-6 text-xl text-purple-100 max-w-2xl mx-auto">
            Join the ranks of innovative leaders harnessing the power of artificial intelligence.
            Contact us today for a personalized consultation.
          </p>
          <div className="mt-10">
            <a
              href="#"
              className="inline-flex items-center justify-center rounded-full bg-white px-8 py-3 text-lg font-semibold text-purple-700 shadow-xl hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-white transition-all duration-300 transform hover:scale-105"
            >
              Contact Our Experts
            </a>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-12 bg-gray-900 text-gray-400 text-center text-sm px-4">
        <div className="max-w-7xl mx-auto">
          <p>&copy; {new Date().getFullYear()} CognitoAI. All rights reserved.</p>
          <p className="mt-2">
            <a href="#" className="text-gray-500 hover:text-white transition-colors duration-200">Privacy Policy</a>
            <span className="mx-2">|</span>
            <a href="#" className="text-gray-500 hover:text-white transition-colors duration-200">Terms of Service</a>
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;