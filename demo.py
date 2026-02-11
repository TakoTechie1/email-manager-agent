#!/usr/bin/env python3
"""
Demo: Email Manager Agent - Processing Real-World Emails

This script demonstrates the Email Manager Agent processing various types of emails
and extracting actionable intelligence.
"""

from src.agents.email_parser import EmailParserAgent
import json
import os

# Initialize the agent
def main():
      api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
              print("Error: ANTHROPIC_API_KEY not set")
              return

    agent = EmailParserAgent(api_key=api_key)

    # Sample emails to process
    sample_emails = [
              """
                      From: boss@company.com
                              Subject: Q1 Performance Review - Action Required

                                              Hi Alex,

                                                              Your Q1 performance review is ready. I need you to:
                                                                      1. Review the attached PDF by Friday (Feb 15)
                                                                              2. Schedule a 30-minute follow-up meeting with me
                                                                                      3. Provide feedback on your goals for Q2

                                                                                                      This is high priority. Let me know if you have any questions.
                                                                                                              
                                                                                                                      Best regards,
                                                                                                                              Manager
                                                                                                                                      """,

              """
                      From: marketing@newsletter.com
                              Subject: Limited Time: 50% OFF Your Subscription!

                                              SPECIAL OFFER TODAY ONLY!

                                                              Don't miss out on our amazing sale...
                                                                      """,

              """
                      From: client@startup.com
                              Subject: Project Update - Blockers Need Resolution

                                              Team,

                                                              We're facing some blockers on the Dashboard module:
                                                                      - API integration incomplete (due by Feb 20)
                                                                              - UI design review pending
                                                                                      - Performance testing failed

                                                                                                      Please prioritize these. Let's sync tomorrow at 10 AM.
                                                                                                              
                                                                                                                      Regards,
                                                                                                                              Client
                                                                                                                                      """
    ]

    # Process each email
    print("=" * 80)
    print("EMAIL MANAGER AGENT - DEMO PROCESSING")
    print("=" * 80)

    for i, email in enumerate(sample_emails, 1):
              print(f"\n[EMAIL {i}]")
              print("-" * 80)
              print("Processing email...")

        # Extract email info
              result = agent.extract_email_info(email)

        # Display results
              print(json.dumps(result, indent=2))
              print()

        # Extract category
              category = agent.categorize_email(email)
              print(f"📂 Category: {category}")

        # Extract actions
              actions = agent.extract_actions(email)
              if actions:
                            print(f"✓ Actions extracted: {len(actions)} items")
                            for action in actions:
                                              print(f"  • {action}")

                        print("-" * 80)

    print("\n✨ Demo completed! The Email Manager Agent is working efficiently.")
    print("   - Extracted key information from emails")
    print("   - Categorized based on content")
    print("   - Identified actionable items and deadlines")
    print("   - Suitable for daily email processing workflows")

if __name__ == "__main__":
      main()
