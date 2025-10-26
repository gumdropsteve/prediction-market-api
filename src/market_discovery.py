"""Market discovery using Polymarket's Gamma API"""
import json
import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta


class MarketDiscovery:
    """Find Polymarket markets based on betting intent"""

    GAMMA_API_BASE = "https://gamma-api.polymarket.com"

    def __init__(self):
        pass

    def find_market(self, intent: Dict) -> Dict:
        """
        Find the best matching market for a betting intent.

        Args:
            intent: Parsed betting intent with team, sport, time_constraint

        Returns:
            Market data including:
            {
                "condition_id": "0x...",
                "tokens": [{"token_id": "...", "outcome": "Yes/No"}],
                "market_slug": "...",
                "question": "...",
                "end_date": "..."
            }
        """
        team = intent.get("team")
        sport = intent.get("sport")
        time_constraint = intent.get("time_constraint")

        # Build search parameters
        params = {
            "closed": False,  # Only open markets
            "limit": 50,
            "order": "volume24hr",
            "ascending": False
        }

        # Add category filter if we can infer it
        if sport:
            category = self._map_sport_to_category(sport)
            if category:
                params["category"] = category

        # Fetch markets
        response = requests.get(f"{self.GAMMA_API_BASE}/markets", params=params)
        response.raise_for_status()
        markets = response.json()

        # Filter and rank markets
        candidates = []
        for market in markets:
            # Check if team name is in the question or title
            question = market.get("question", "").lower()
            title = market.get("title", "").lower()
            description = market.get("description", "").lower()

            team_lower = team.lower()

            if team_lower in question or team_lower in title or team_lower in description:
                score = self._score_market(market, intent)
                candidates.append((score, market))

        if not candidates:
            raise ValueError(f"No active markets found for {team}")

        # Sort by score (highest first)
        candidates.sort(key=lambda x: x[0], reverse=True)
        best_market = candidates[0][1]

        # Determine which outcome token corresponds to the team
        outcome_token = self._identify_team_token(best_market, team)

        return {
            "condition_id": best_market.get("conditionId"),
            "token_id": outcome_token["token_id"],
            "outcome": outcome_token["outcome"],
            "market_slug": best_market.get("slug"),
            "question": best_market.get("question"),
            "description": best_market.get("description"),
            "end_date": best_market.get("endDate"),
            "neg_risk": best_market.get("negRisk", False),
            "tick_size": best_market.get("minimumTickSize", "0.01"),
            "current_price": outcome_token.get("price", 0.5)
        }

    def _map_sport_to_category(self, sport: str) -> Optional[str]:
        """Map sport names to Polymarket categories"""
        sport_map = {
            "football": "sports",
            "basketball": "sports",
            "baseball": "sports",
            "soccer": "sports",
            "hockey": "sports",
            "cfb": "sports",
            "nfl": "sports",
            "nba": "sports",
            "mlb": "sports",
        }
        return sport_map.get(sport.lower(), "sports")

    def _score_market(self, market: Dict, intent: Dict) -> float:
        """
        Score a market based on how well it matches the intent.
        Higher scores are better matches.
        """
        score = 0.0
        team = intent.get("team", "").lower()
        time_constraint = intent.get("time_constraint")

        question = market.get("question", "").lower()
        title = market.get("title", "").lower()

        # Exact team name match in question (high priority)
        if team in question:
            score += 100

        # Team name in title
        if team in title:
            score += 50

        # Time relevance
        if time_constraint in ["now", "today"]:
            end_date_str = market.get("endDate")
            if end_date_str:
                try:
                    end_date = datetime.fromisoformat(end_date_str.replace("Z", "+00:00"))
                    now = datetime.now(end_date.tzinfo)

                    # Market ending soon (within 24 hours)
                    if end_date - now < timedelta(hours=24):
                        score += 75

                    # Market ending very soon (within 6 hours)
                    if end_date - now < timedelta(hours=6):
                        score += 100
                except:
                    pass

        # Prefer higher volume markets (more liquidity)
        volume = market.get("volume24hr", 0)
        score += min(volume / 10000, 25)  # Cap at 25 points

        return score

    def _identify_team_token(self, market: Dict, team: str) -> Dict:
        """
        Identify which outcome token corresponds to betting on the team.

        The API returns outcomes, outcomePrices, and clobTokenIds as JSON strings.
        """
        # Parse JSON strings to lists
        outcomes_str = market.get("outcomes", "[]")
        prices_str = market.get("outcomePrices", "[]")
        token_ids_str = market.get("clobTokenIds", "[]")

        outcomes = json.loads(outcomes_str) if isinstance(outcomes_str, str) else outcomes_str
        prices = json.loads(prices_str) if isinstance(prices_str, str) else prices_str
        token_ids = json.loads(token_ids_str) if isinstance(token_ids_str, str) else token_ids_str

        team_lower = team.lower()

        # Find the outcome that matches the team
        for i, outcome in enumerate(outcomes):
            if team_lower in outcome.lower():
                return {
                    "token_id": token_ids[i],
                    "outcome": outcome,
                    "price": float(prices[i]) if i < len(prices) else 0.5
                }

        # If we can't find an exact match, return the first outcome
        # This shouldn't happen if the market was found correctly
        if outcomes and token_ids:
            return {
                "token_id": token_ids[0],
                "outcome": outcomes[0],
                "price": float(prices[0]) if prices else 0.5
            }

        raise ValueError(f"Could not identify outcome token for team {team}")


if __name__ == "__main__":
    # Test market discovery
    discovery = MarketDiscovery()

    test_intents = [
        {"team": "LSU", "sport": "football", "time_constraint": "now", "amount": 50},
        {"team": "Texas A&M", "sport": "football", "time_constraint": "today", "amount": 100}
    ]

    for intent in test_intents:
        print(f"\n{'='*60}")
        print(f"Intent: {intent}")
        try:
            market = discovery.find_market(intent)
            print(f"\nFound market:")
            print(f"  Question: {market['question']}")
            print(f"  Slug: {market['market_slug']}")
            print(f"  Token: {market['outcome']} - {market['token_id']}")
            print(f"  Current price: {market['current_price']}")
            print(f"  End date: {market['end_date']}")
        except Exception as e:
            print(f"Error: {e}")
