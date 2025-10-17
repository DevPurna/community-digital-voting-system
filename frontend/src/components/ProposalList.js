import React from 'react';
import ProposalCard from './ProposalCard';

const ProposalList = ({ proposals, onUpdate, currentVoter }) => {
  const activeProposals = proposals.filter((p) => p.status === 'active');
  const closedProposals = proposals.filter((p) => p.status === 'closed');
  const expiredProposals = proposals.filter((p) => p.status === 'expired');

  return (
    <div>
      {activeProposals.length > 0 && (
        <div className="mb-8">
          <h2 className="text-2xl font-bold mb-4 text-green-700">Active Proposals</h2>
          {activeProposals.map((proposal) => (
            <ProposalCard
              key={proposal.id}
              proposal={proposal}
              onUpdate={onUpdate}
              currentVoter={currentVoter}
            />
          ))}
        </div>
      )}

      {closedProposals.length > 0 && (
        <div className="mb-8">
          <h2 className="text-2xl font-bold mb-4 text-red-700">Closed Proposals</h2>
          {closedProposals.map((proposal) => (
            <ProposalCard
              key={proposal.id}
              proposal={proposal}
              onUpdate={onUpdate}
              currentVoter={currentVoter}
            />
          ))}
        </div>
      )}

      {expiredProposals.length > 0 && (
        <div className="mb-8">
          <h2 className="text-2xl font-bold mb-4 text-gray-700">Expired Proposals</h2>
          {expiredProposals.map((proposal) => (
            <ProposalCard
              key={proposal.id}
              proposal={proposal}
              onUpdate={onUpdate}
              currentVoter={currentVoter}
            />
          ))}
        </div>
      )}

      {proposals.length === 0 && (
        <p className="text-center text-gray-500 text-lg">No proposals yet. Create one to get started!</p>
      )}
    </div>
  );
};

export default ProposalList;