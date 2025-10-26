"""Natural language intent parser using Claude API"""
import json
from typing import Dict, Optional
from anthropic import Anthropic


class IntentParser:
    """Parse natural language betting commands into structured data"""

    def __init__(self, api_key: str):
        self.client = Anthropic(api_key=api_key)

    def parse(self, user_input: str) -> Dict:
        """
        Parse a natural language betting command.

        Args:
            user_input: Natural language command like "Bet 50 on LSU now"

        Returns:
            Dictionary with structured betting intent:
            {
                "team": "LSU",
                "amount": 50.0,
                "time_constraint": "now",
                "sport": "football",
                "confidence": 0.95
            }
        """
        prompt = f"""Parse this betting command into structured JSON.

User command: "{user_input}"

Extract the following information:
- team: The team name they want to bet on
- amount: The bet amount in USDC (numeric value only)
- time_constraint: "now", "today", "this_week", or null
- sport: The sport type (football, basketball, baseball, etc.) - infer from context
- confidence: Your confidence in this parsing (0-1)

Return ONLY valid JSON with these exact keys. If you can't determine a value, use null.

Example output:
{{"team": "LSU", "amount": 50.0, "time_constraint": "now", "sport": "football", "confidence": 0.95}}"""

        response = self.client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )

        # Extract JSON from response
        content = response.content[0].text.strip()

        # Remove markdown code blocks if present
        if content.startswith("```"):
            lines = content.split("\n")
            content = "\n".join(lines[1:-1]) if len(lines) > 2 else content
            if content.startswith("json"):
                content = content[4:].strip()

        try:
            intent = json.loads(content)

            # Validate required fields
            if not intent.get("team"):
                raise ValueError("Could not determine which team to bet on")
            if not intent.get("amount"):
                raise ValueError("Could not determine bet amount")

            return intent
        except json.JSONDecodeError as e:
            raise ValueError(f"Failed to parse betting intent: {e}")


if __name__ == "__main__":
    # Test the parser
    import os
    from dotenv import load_dotenv

    load_dotenv()
    parser = IntentParser(os.getenv("ANTHROPIC_API_KEY"))

    test_commands = [
        "Bet 50 USDC on LSU now",
        "Put 100 on Texas A&M for the game happening right now",
        "I want to bet 25 on the Lakers tonight"
    ]

    for cmd in test_commands:
        print(f"\nCommand: {cmd}")
        try:
            result = parser.parse(cmd)
            print(f"Parsed: {json.dumps(result, indent=2)}")
        except Exception as e:
            print(f"Error: {e}")
