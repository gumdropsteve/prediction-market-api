"""Test the bot in dry-run mode without requiring API keys"""
import sys
sys.path.insert(0, 'src')

from market_discovery import MarketDiscovery

def simulate_bot_flow(command: str, intent: dict):
    """Simulate the full bot flow in dry-run mode"""

    print("\n" + "="*60)
    print(f"Processing command: '{command}'")
    print("="*60)

    # Step 1: Parse intent (simulated)
    print("\n[1/3] Parsing intent...")
    print(f"✓ Parsed intent:")
    print(f"  Team: {intent['team']}")
    print(f"  Amount: {intent['amount']} USDC")
    print(f"  Sport: {intent.get('sport', 'unknown')}")
    print(f"  Time: {intent.get('time_constraint', 'any')}")

    # Step 2: Find the market
    print("\n[2/3] Finding market...")
    try:
        discovery = MarketDiscovery()
        market = discovery.find_market(intent)

        print(f"✓ Found market:")
        print(f"  Question: {market['question']}")
        print(f"  Outcome: {market['outcome']}")
        print(f"  Current price: {market['current_price']:.3f}")
        print(f"  Slug: {market['market_slug']}")

        # Calculate expected shares
        expected_shares = intent['amount'] / market['current_price']
        print(f"  Expected shares: ~{expected_shares:.2f} (at current price)")

    except Exception as e:
        print(f"❌ Failed to find market: {e}")
        return

    # Step 3: Execute trade (dry-run)
    print("\n[3/3] Executing trade...")
    print("⚠️  DRY RUN - Would execute:")
    print(f"  Buy {market['outcome']} tokens")
    print(f"  Amount: {intent['amount']} USDC")
    print(f"  Token ID: {market['token_id'][:30]}...")
    print(f"  At price: ~{market['current_price']:.3f} per share")

    print("\n✅ DRY RUN SUCCESS - No real trade executed")
    print("="*60)


if __name__ == "__main__":
    print("\n" + "="*60)
    print("Polymarket Natural Language Betting Bot - DRY RUN TEST")
    print("="*60)
    print("\nThis demonstrates the bot's capabilities without executing real trades.")

    # Test cases
    test_cases = [
        (
            "Bet 50 USDC on LSU now",
            {"team": "LSU", "amount": 50, "sport": "football", "time_constraint": "now"}
        ),
        (
            "Put 100 on Texas A&M for the game happening right now",
            {"team": "Texas A&M", "amount": 100, "sport": "football", "time_constraint": "now"}
        )
    ]

    for command, intent in test_cases:
        simulate_bot_flow(command, intent)
        print()

    print("\n" + "="*60)
    print("Test Complete!")
    print("="*60)
    print("\nTo use the real bot:")
    print("1. Set ANTHROPIC_API_KEY in .env for full NL parsing")
    print("2. Set Polymarket credentials to execute real trades")
    print("3. Run: cd src && python3.11 main.py")
    print()
