-- Sample proposals for testing
INSERT INTO proposals (title, description, deadline, status) VALUES
('Community Park Renovation', 'Should we renovate the community park with new playground equipment?', datetime('now', '+2 days'), 'active'),
('Weekend Farmers Market', 'Proposal to start a weekend farmers market in the town square', datetime('now', '+3 days'), 'active'),
('New Library Hours', 'Extend library hours to include Sundays', datetime('now', '-1 day'), 'expired');

-- Sample votes
INSERT INTO votes (proposal_id, voter_name, vote) VALUES
(1, 'John Doe', 'yes'),
(1, 'Jane Smith', 'yes'),
(1, 'Bob Johnson', 'no'),
(2, 'Alice Brown', 'yes'),
(2, 'Charlie Wilson', 'abstain');