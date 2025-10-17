import React, { useState } from "react";
import { createProposal } from "../services/api";

const CreateProposal = ({ onProposalCreated }) => {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [daysUntilDeadline, setDaysUntilDeadline] = useState(2);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [showForm, setShowForm] = useState(false);
  const [success, setSuccess] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");
    setSuccess("");

    try { // Calculate deadline date
      const deadline = new Date();
      deadline.setDate(deadline.getDate() + parseInt(daysUntilDeadline));

      await createProposal({
        title,
        description,
        deadline: deadline.toISOString(),
      });

      setSuccess("Proposal created successfully!");
      setTitle("");
      setDescription("");
      setDaysUntilDeadline(2);

      setTimeout(() => {
        setShowForm(false);
        setSuccess("");
        onProposalCreated();
      }, 1500);
    } catch (err) {
      setError(err.response?.data?.detail || "Failed to create proposal");
    } finally {
      setLoading(false);
    }
  };

  if (!showForm) {
    return (
      <button
        onClick={() => setShowForm(true)}
        className="mb-6 bg-blue-500 text-white px-6 py-3 rounded-lg hover:bg-blue-600 font-semibold"
      >
        + Create New Proposal
      </button>
    );
  }

  return (
    <div className="mb-6 border rounded-lg p-6 bg-white shadow-md">
      <h2 className="text-2xl font-bold mb-4">Create New Proposal</h2>
      <form onSubmit={handleSubmit}>
        <div className="mb-4">
          <label className="block text-sm font-semibold mb-2">Title</label>
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            required
            className="w-full border rounded px-3 py-2"
            placeholder="Enter proposal title"
          />
        </div>

        <div className="mb-4">
          <label className="block text-sm font-semibold mb-2">
            Description
          </label>
          <textarea
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            required
            rows="4"
            className="w-full border rounded px-3 py-2"
            placeholder="Describe your proposal"
          />
        </div>

        <div className="mb-4">
          <label className="block text-sm font-semibold mb-2">
            Days Until Deadline
          </label>
          <input
            type="number"
            value={daysUntilDeadline}
            onChange={(e) => setDaysUntilDeadline(e.target.value)}
            min="1"
            max="30"
            required
            className="w-full border rounded px-3 py-2"
          />
        </div>

        <div className="flex gap-2">
          <button
            type="submit"
            disabled={loading}
            className="bg-green-500 text-white px-6 py-2 rounded hover:bg-green-600 disabled:bg-gray-400"
          >
            {loading ? "Creating..." : "Create Proposal"}
          </button>
          <button
            type="button"
            onClick={() => setShowForm(false)}
            className="bg-gray-500 text-white px-6 py-2 rounded hover:bg-gray-600"
          >
            Cancel
          </button>
        </div>

        {error && <p className="mt-2 text-red-600">{error}</p>}
        {success && <p className="mt-2 text-green-600">{success}</p>}
      </form>
    </div>
  );
};

export default CreateProposal;
