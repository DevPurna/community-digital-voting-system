import React, { useState, useEffect } from 'react';
import { submitVote, revokeVote } from '../services/api';

const ProposalCard = ({ proposal, onUpdate, currentVoter }) => {
  const [timeRemaining, setTimeRemaining] = useState('');
  const [voting, setVoting] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  useEffect(() => {
    const calculateTimeRemaining = () => {
      const deadline = new Date(proposal.deadline);
      const now = new Date();
      const diff = deadline - now;

      if (diff <= 0) {
        return 'Expired';
      }

      const days = Math.floor(diff / (1000 * 60 * 60 * 24));
      const hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
      const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));

      return `${days}d ${hours}h ${minutes}m`;
    };

    setTimeRemaining(calculateTimeRemaining());
    const interval = setInterval(() => {
      setTimeRemaining(calculateTimeRemaining());
    }, 60000); // Update every minute

    return () => clearInterval(interval);
  }, [proposal.deadline]);

  const handleVote = async (voteType) => {
    if (!currentVoter) {
      setError('Please enter your name first');
      return;
    }

    setVoting(true);
    setError('');
    setSuccess('');

    try {
      await submitVote(proposal.id, {
        voter_name: currentVoter,
        vote: voteType,
      });
      setSuccess(`Vote "${voteType}" submitted successfully!`);
      setTimeout(() => {
        onUpdate();
      }, 1000);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to submit vote');
    } finally {
      setVoting(false);
    }
  };

  const getStatusBadge = () => {
    const colors = {
      active: 'bg-green-500',
      closed: 'bg-red-500',
      expired: 'bg-gray-500',
    };
    return (
      <span className={`px-3 py-1 rounded-full text-white text-sm ${colors[proposal.status]}`}>
        {proposal.status.toUpperCase()}
      </span>
    );
  };

  const totalVotes = proposal.yes_count + proposal.no_count + proposal.abstain_count;

  return (
    <div className="border rounded-lg p-6 shadow-md mb-4 bg-white">
      <div className="flex justify-between items-start mb-4">
        <h3 className="text-xl font-bold">{proposal.title}</h3>
        {getStatusBadge()}
      </div>

      <p className="text-gray-700 mb-4">{proposal.description}</p>

      <div className="mb-4">
        <p className="text-sm text-gray-600">
          <strong>Created:</strong> {new Date(proposal.created_at).toLocaleString()}
        </p>
        <p className="text-sm text-gray-600">
          <strong>Deadline:</strong> {new Date(proposal.deadline).toLocaleString()}
        </p>
        {proposal.status === 'active' && (
          <p className="text-sm font-semibold text-blue-600">
            <strong>Time Remaining:</strong> {timeRemaining}
          </p>
        )}
      </div>

      {/* Vote Counts */}
      <div className="mb-4">
        <h4 className="font-semibold mb-2">Vote Results (Total: {totalVotes})</h4>
        <div className="space-y-2">
          <div className="flex items-center">
            <span className="w-20 text-sm">Yes:</span>
            <div className="flex-1 bg-gray-200 rounded-full h-4">
              <div
                className="bg-green-500 h-4 rounded-full"
                style={{ width: totalVotes ? `${(proposal.yes_count / totalVotes) * 100}%` : '0%' }}
              ></div>
            </div>
            <span className="ml-2 text-sm font-semibold">{proposal.yes_count}</span>
          </div>
          <div className="flex items-center">
            <span className="w-20 text-sm">No:</span>
            <div className="flex-1 bg-gray-200 rounded-full h-4">
              <div
                className="bg-red-500 h-4 rounded-full"
                style={{ width: totalVotes ? `${(proposal.no_count / totalVotes) * 100}%` : '0%' }}
              ></div>
            </div>
            <span className="ml-2 text-sm font-semibold">{proposal.no_count}</span>
          </div>
          <div className="flex items-center">
            <span className="w-20 text-sm">Abstain:</span>
            <div className="flex-1 bg-gray-200 rounded-full h-4">
              <div
                className="bg-gray-400 h-4 rounded-full"
                style={{ width: totalVotes ? `${(proposal.abstain_count / totalVotes) * 100}%` : '0%' }}
              ></div>
            </div>
            <span className="ml-2 text-sm font-semibold">{proposal.abstain_count}</span>
          </div>
        </div>
      </div>

      {/* Voting Buttons */}
      {proposal.status === 'active' && (
        <div className="flex gap-2">
          <button
            onClick={() => handleVote('yes')}
            disabled={voting}
            className="bg-green-500 text-white px-4 py-2 rounded hover:bg-green-600 disabled:bg-gray-400"
          >
            Vote Yes
          </button>
          <button
            onClick={() => handleVote('no')}
            disabled={voting}
            className="bg-red-500 text-white px-4 py-2 rounded hover:bg-red-600 disabled:bg-gray-400"
          >
            Vote No
          </button>
          <button
            onClick={() => handleVote('abstain')}
            disabled={voting}
            className="bg-gray-500 text-white px-4 py-2 rounded hover:bg-gray-600 disabled:bg-gray-400"
          >
            Abstain
          </button>
        </div>
      )}

      {/* Messages */}
      {error && <p className="mt-2 text-red-600 text-sm">{error}</p>}
      {success && <p className="mt-2 text-green-600 text-sm">{success}</p>}
    </div>
  );
};

export default ProposalCard;