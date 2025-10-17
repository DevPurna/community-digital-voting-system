import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Proposals
export const getProposals = async () => {
  const response = await api.get('/proposals/');
  return response.data;
};

export const getProposal = async (id) => {
  const response = await api.get(`/proposals/${id}`);
  return response.data;
};

export const createProposal = async (proposalData) => {
  const response = await api.post('/proposals/', proposalData);
  return response.data;
};

export const closeProposal = async (id) => {
  const response = await api.patch(`/proposals/${id}/close`);
  return response.data;
};

// Votes
export const submitVote = async (proposalId, voteData) => {
  const response = await api.post(`/proposals/${proposalId}/vote`, voteData);
  return response.data;
};

export const revokeVote = async (voteId) => {
  const response = await api.delete(`/votes/${voteId}`);
  return response.data;
};

export default api;