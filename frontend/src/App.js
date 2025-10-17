import React, { useState, useEffect } from 'react';
import { getProposals } from './services/api';
import CreateProposal from './components/CreateProposal';
import ProposalList from './components/ProposalList';
import './App.css';

function App() {
  const [proposals, setProposals] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [currentVoter, setCurrentVoter] = useState(
    localStorage.getItem('voterName') || ''
  );

  const fetchProposals = async () => {
    try {
      setLoading(true);
      const data = await getProposals();
      setProposals(data);
      setError('');
    } catch (err) {
      setError('Failed to load proposals. Make sure the backend is running.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProposals();
  }, []);

  const handleVoterNameChange = (e) => {
    const name = e.target.value;
    setCurrentVoter(name);
    localStorage.setItem('voterName', name);
  };

  return (
    <div className="App">
      <header className="bg-blue-600 text-white p-6 shadow-lg">
        <div className="container mx-auto">
          <h1 className="text-3xl font-bold">Community Digital Voting System</h1>
          <p className="mt-2">Vote on community proposals and make your voice heard</p>
        </div>
      </header>

      <main className="container mx-auto px-4 py-8">
        {/* Voter Name Input */}
        <div className="mb-6 bg-white p-4 rounded-lg shadow">
          <label className="block text-sm font-semibold mb-2">Your Name (required to vote):</label>
          <input
            type="text"
            value={currentVoter}
            onChange={handleVoterNameChange}
            placeholder="Enter your name"
            className="border rounded px-3 py-2 w-full max-w-md"
          />
        </div>

        {/* Create Proposal Section */}
        <CreateProposal onProposalCreated={fetchProposals} />

        {/* Loading State */}
        {loading && <p className="text-center text-gray-600">Loading proposals...</p>}

        {/* Error State */}
        {error && <p className="text-center text-red-600">{error}</p>}

        {/* Proposals List */}
        {!loading && !error && (
          <ProposalList
            proposals={proposals}
            onUpdate={fetchProposals}
            currentVoter={currentVoter}
          />
        )}
      </main>

      <footer className="bg-gray-800 text-white p-4 mt-12">
        <div className="container mx-auto text-center">
          <p>&copy; 2024 Community Digital Voting System</p>
        </div>
      </footer>
    </div>
  );
}

export default App;