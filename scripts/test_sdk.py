"""
Sample script demonstrating Python SDK usage for the Voting System
"""

import voting_sdk
from voting_sdk.api import proposals_api, votes_api
from voting_sdk.model.proposal_create import ProposalCreate
from voting_sdk.model.vote_create import VoteCreate
from datetime import datetime, timedelta

def main():
    # Configure API client
    configuration = voting_sdk.Configuration(
        host = "http://localhost:8000"
    )
    
    # Create API client
    with voting_sdk.ApiClient(configuration) as api_client:
        # Create API instances
        proposals = proposals_api.ProposalsApi(api_client)
        votes = votes_api.VotesApi(api_client)
        
        print("="*60)
        print("Community Digital Voting System - SDK Demo")
        print("="*60)
        
        # 1. Create a new proposal
        print("\n1. Creating a new proposal...")
        deadline = datetime.utcnow() + timedelta(days=3)
        new_proposal = ProposalCreate(
            title="SDK Test Proposal",
            description="This proposal was created using the Python SDK",
            deadline=deadline.isoformat()
        )
        
        try:
            created = proposals.proposals_post(proposal_create=new_proposal)
            print(f"✅ Proposal created with ID: {created.id}")
            print(f"   Title: {created.title}")
            print(f"   Status: {created.status}")
            proposal_id = created.id
        except Exception as e:
            print(f"❌ Error creating proposal: {e}")
            return
        
        # 2. Get all proposals
        print("\n2. Fetching all proposals...")
        try:
            all_proposals = proposals.proposals_get()
            print(f"✅ Found {len(all_proposals)} proposal(s)")
            for p in all_proposals:
                print(f"   - {p.title} (Status: {p.status})")
        except Exception as e:
            print(f"❌ Error fetching proposals: {e}")
        
        # 3. Get specific proposal
        print(f"\n3. Fetching proposal #{proposal_id}...")
        try:
            specific = proposals.proposals_proposal_id_get(proposal_id)
            print(f"✅ Proposal details:")
            print(f"   Title: {specific.title}")
            print(f"   Description: {specific.description}")
            print(f"   Yes: {specific.yes_count}, No: {specific.no_count}, Abstain: {specific.abstain_count}")
        except Exception as e:
            print(f"❌ Error fetching proposal: {e}")
        
        # 4. Submit votes
        print(f"\n4. Submitting votes on proposal #{proposal_id}...")
        voters = [
            ("Alice", "yes"),
            ("Bob", "yes"),
            ("Charlie", "no"),
            ("Diana", "abstain")
        ]
        
        for voter_name, vote_choice in voters:
            try:
                vote_data = VoteCreate(
                    voter_name=voter_name,
                    vote=vote_choice
                )
                vote_response = proposals.proposals_proposal_id_vote_post(
                    proposal_id, 
                    vote_create=vote_data
                )
                print(f"✅ {voter_name} voted '{vote_choice}' (Vote ID: {vote_response.id})")
            except Exception as e:
                print(f"❌ Error submitting vote for {voter_name}: {e}")
        
        # 5. Check updated vote counts
        print(f"\n5. Checking updated vote counts...")
        try:
            updated = proposals.proposals_proposal_id_get(proposal_id)
            print(f"✅ Updated vote counts:")
            print(f"   Yes: {updated.yes_count}")
            print(f"   No: {updated.no_count}")
            print(f"   Abstain: {updated.abstain_count}")
            print(f"   Total: {updated.yes_count + updated.no_count + updated.abstain_count}")
        except Exception as e:
            print(f"❌ Error fetching updated counts: {e}")
        
        # 6. Try to vote twice (should fail)
        print(f"\n6. Testing duplicate vote prevention...")
        try:
            duplicate_vote = VoteCreate(
                voter_name="Alice",
                vote="no"
            )
            proposals.proposals_proposal_id_vote_post(proposal_id, vote_create=duplicate_vote)
            print("❌ Duplicate vote was allowed (unexpected!)")
        except Exception as e:
            print(f"✅ Duplicate vote correctly rejected: {str(e)[:80]}")
        
        # 7. Close the proposal
        print(f"\n7. Closing proposal #{proposal_id}...")
        try:
            closed = proposals.proposals_proposal_id_close_patch(proposal_id)
            print(f"✅ Proposal closed. New status: {closed.status}")
        except Exception as e:
            print(f"❌ Error closing proposal: {e}")
        
        # 8. Try to vote on closed proposal (should fail)
        print(f"\n8. Testing voting on closed proposal...")
        try:
            vote_on_closed = VoteCreate(
                voter_name="Eve",
                vote="yes"
            )
            proposals.proposals_proposal_id_vote_post(proposal_id, vote_create=vote_on_closed)
            print("❌ Vote on closed proposal was allowed (unexpected!)")
        except Exception as e:
            print(f"✅ Vote on closed proposal correctly rejected: {str(e)[:80]}")
        
        print("\n" + "="*60)
        print("SDK Demo completed successfully!")
        print("="*60)

if __name__ == "__main__":
    main()