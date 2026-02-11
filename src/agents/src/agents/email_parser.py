"""Email Parser Agent - Intelligently extracts and categorizes emails using Claude AI"""

from typing import Dict, List, Optional
from anthropic import Anthropic
import json

class EmailParserAgent:
      """Multi-agent system for parsing and analyzing emails"""

    def __init__(self, api_key: str):
              self.client = Anthropic()
              self.api_key = api_key
              self.model = "claude-3-5-sonnet-20241022"
              self.conversation_history = []

    def extract_email_info(self, email_content: str) -> Dict:
              """Extract key information from email"""

        self.conversation_history = []

        response = self.client.messages.create(
                      model=self.model,
                      max_tokens=2048,
                      system="You are an expert email analyzer. Extract structured information from emails.",
                      messages=[{
                                        "role": "user",
                                        "content": f"""Analyze this email and extract the following information:
                                        1. Sender
                                        2. Subject
                                        3. Main Content Summary (2-3 sentences)
                                        4. Priority (High/Medium/Low)
                                        5. Category (Work/Personal/Promotions/Finance/Other)
                                        6. Action Items (list of tasks)
                                        7. Deadlines (if any)

                                        Email:
                                        {email_content}

                                        Return as JSON."""
                      }]
        )

        try:
                      result = json.loads(response.content[0].text)
                      return result
                  except:
            return {"error": "Failed to parse email", "raw": response.content[0].text}

                        def categorize_email(self, email_content: str) -> str:
                                  """Categorize email into predefined categories"""

        response = self.client.messages.create(
                      model=self.model,
                      max_tokens=100,
                      messages=[{
                                        "role": "user",
                                        "content": f"""Categorize this email into ONE category:
                                        - Work
                                        - Personal
                                        - Promotions
                                        - Finance
                                        - Support
                                        - Other

                                        Email snippet: {email_content[:200]}...

                                        Reply with just the category name."""
                      }]
        )

        return response.content[0].text.strip()

    def extract_actions(self, email_content: str) -> List[Dict]:
              """Extract actionable items from email"""

        response = self.client.messages.create(
                      model=self.model,
                      max_tokens=1024,
                      messages=[{
                                        "role": "user",
                                        "content": f"""Extract all actionable items from this email as JSON array.
                                        Each item should have: action, priority, estimated_due_date

                                        Email:
                                        {email_content}

                                        Return as JSON array."""
                      }]
        )

        try:
                      return json.loads(response.content[0].text)
                  except:
            return []

    def process_email_batch(self, emails: List[str]) -> List[Dict]:
              """Process multiple emails efficiently"""
              return [self.extract_email_info(email) for email in emails]
