"""
E-Voting System Data Setup Script
Initializes sample data for the voting system
"""

import sys
import os
from database import Database

def create_sample_data():
    """Create sample data for demonstration"""
    print("Creating sample data...")
    
    try:
        db = Database()
        
        # Add sample candidates
        candidates = [
            ("C001", "John Smith", "Democratic Party"),
            ("C002", "Sarah Johnson", "Republican Party"),
            ("C003", "Michael Brown", "Green Party"),
            ("C004", "Emily Davis", "Independent"),
            ("C005", "Robert Wilson", "Liberal Party")
        ]
        
        for candidate_id, name, party in candidates:
            db.add_candidate(candidate_id, name, party)
        
        # Add sample voters
        voters = [
            ("V001", "Alice Thompson", "voter123"),
            ("V002", "Bob Martinez", "secure456"),
            ("V003", "Carol Lee", "vote789"),
            ("V004", "David Kim", "election321"),
            ("V005", "Eva Rodriguez", "democracy654"),
            ("V006", "Frank Chen", "ballot987"),
            ("V007", "Grace Wilson", "civic123"),
            ("V008", "Henry Taylor", "poll456"),
            ("V009", "Iris Anderson", "vote789"),
            ("V010", "Jack Thomas", "civic321")
        ]
        
        for voter_id, name, password in voters:
            db.add_voter(voter_id, name, password)
        
        print("✓ Sample data created successfully!")
        print("\nDefault Admin Credentials:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nSample Voter Credentials:")
        print("  Voter ID: V001, Password: voter123")
        print("  Voter ID: V002, Password: secure456")
        print("  (and 8 more voters...)")
        
        return True
        
    except Exception as e:
        print(f"✗ Failed to create sample data: {str(e)}")
        return False

def main():
    """Main setup function"""
    print("=" * 50)
    print("E-VOTING SYSTEM DATA SETUP")
    print("=" * 50)
    
    # Create sample data
    if not create_sample_data():
        print("\nSetup failed during data creation.")
        return False
    
    print("\n" + "=" * 50)
    print("DATA SETUP COMPLETED SUCCESSFULLY!")
    print("=" * 50)
    print("\nYou can now run the application with:")
    print("  python main.py")
    print("\nFeatures available:")
    print("  • Admin login and management")
    print("  • Voter authentication and voting")
    print("  • Real-time results with charts")
    print("  • Export functionality")
    print("  • Audit logging")
    print("\nEnjoy your E-Voting System!")
    
    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)