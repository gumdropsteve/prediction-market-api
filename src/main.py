"""Main CLI interface for natural language Polymarket betting"""
import os
import sys
from typing import Optional
from dotenv import load_dotenv

from intent_parser import IntentParser
from market_discovery import MarketDiscovery
from trade_executor import TradeExecutor


class PolymarketBot:
    """Natural language betting bot for Polymarket"""

    def __init__(
        self,
        anthropic_api_key: str,
        polymarket_private_key: str,
        polymarket_funder: str,
        polymarket_sig_type: int = 1,
        dry_run: bool = False,
        max_bet_amount: float = 1000.0
    ):
        """
        Initialize the bot.

        Args:
            anthropic_api_key: Claude API key for intent parsing
            polymarket_private_key: Polygon private key
            polymarket_funder: Proxy wallet address
            polymarket_sig_type: Signature type (0=EOA, 1=Magic, 2=Browser)
            dry_run: If True, don't actually execute trades
            max_bet_amount: Maximum allowed bet in USDC (safety limit)
        """
        self.parser = IntentParser(anthropic_api_key)
        self.discovery = MarketDiscovery()
        self.executor = None if dry_run else TradeExecutor(
            polymarket_private_key,
            polymarket_funder,
            polymarket_sig_type
        )
        self.dry_run = dry_run
        self.max_bet_amount = max_bet_amount

    def process_command(self, command: str) -> dict:
        """
        Process a natural language betting command.

        Args:
            command: Natural language command like "Bet 50 on LSU now"

        Returns:
            Result dictionary with execution details
        """
        print(f"\n{'='*60}")
        print(f"Processing command: '{command}'")
        print(f"{'='*60}")

        # Step 1: Parse the intent
        print("\n[1/3] Parsing intent...")
        try:
            intent = self.parser.parse(command)
            print(f"✓ Parsed intent:")
            print(f"  Team: {intent['team']}")
            print(f"  Amount: {intent['amount']} USDC")
            print(f"  Sport: {intent.get('sport', 'unknown')}")
            print(f"  Time: {intent.get('time_constraint', 'any')}")
            print(f"  Confidence: {intent.get('confidence', 0):.0%}")

            # Safety check: validate bet amount
            if intent['amount'] <= 0:
                return {"success": False, "error": f"Invalid bet amount: {intent['amount']} (must be positive)"}

            if intent['amount'] > self.max_bet_amount:
                return {
                    "success": False,
                    "error": f"Bet amount {intent['amount']} USDC exceeds maximum allowed: {self.max_bet_amount} USDC. "
                           f"Adjust MAX_BET_AMOUNT in .env to increase this limit."
                }

        except Exception as e:
            return {"success": False, "error": f"Failed to parse intent: {e}"}

        # Step 2: Find the market
        print("\n[2/3] Finding market...")
        try:
            market = self.discovery.find_market(intent)
            print(f"✓ Found market:")
            print(f"  Question: {market['question']}")
            print(f"  Outcome: {market['outcome']}")
            print(f"  Current price: {market['current_price']:.3f}")
            print(f"  Slug: {market['market_slug']}")

            # Calculate expected shares
            expected_shares = intent['amount'] / market['current_price']
            print(f"  Expected shares: ~{expected_shares:.2f} (at current price)")
        except Exception as e:
            return {"success": False, "error": f"Failed to find market: {e}"}

        # Step 3: Execute the trade
        print("\n[3/3] Executing trade...")
        if self.dry_run:
            print("✓ DRY RUN - Would execute:")
            print(f"  Buy {market['outcome']} tokens")
            print(f"  Amount: {intent['amount']} USDC")
            print(f"  Token ID: {market['token_id']}")
            return {
                "success": True,
                "dry_run": True,
                "intent": intent,
                "market": market,
                "message": "Dry run - no trade executed"
            }
        else:
            # Confirmation prompt for real trades
            print("\n⚠️  REAL TRADE - Review details:")
            print(f"  Market: {market['question']}")
            print(f"  Betting on: {market['outcome']}")
            print(f"  Amount: {intent['amount']} USDC")
            print(f"  Current price: {market['current_price']:.3f}")
            print(f"  Expected shares: ~{expected_shares:.2f}")
            print(f"\n⚠️  This will spend real money from your wallet!")

            # Get confirmation
            try:
                confirm = input("\nType 'yes' to confirm and execute: ").strip().lower()
                if confirm != 'yes':
                    print("Trade cancelled.")
                    return {"success": False, "error": "Trade cancelled by user"}
            except EOFError:
                # Non-interactive mode (command-line argument)
                print("\n⚠️  Non-interactive mode: Skipping confirmation")
                print("Add --yes flag to auto-confirm (not yet implemented)")
                return {"success": False, "error": "Cannot confirm in non-interactive mode"}

            try:
                result = self.executor.execute_bet(
                    token_id=market['token_id'],
                    amount=intent['amount'],
                    market_info=market
                )
                print(f"✓ Trade executed successfully!")
                print(f"  Order ID: {result.get('order_id', 'unknown')}")
                return result
            except Exception as e:
                return {"success": False, "error": f"Failed to execute trade: {e}"}

    def interactive_mode(self):
        """Run the bot in interactive mode"""
        print("\n" + "="*60)
        print("Polymarket Natural Language Betting Bot")
        print("="*60)
        print("\nEnter betting commands in natural language.")
        print("Examples:")
        print("  - 'Bet 50 USDC on LSU now'")
        print("  - 'Put 100 on the Lakers tonight'")
        print("  - 'I want to bet 25 on Texas A&M'")
        print("\nType 'quit' or 'exit' to stop.\n")

        if self.dry_run:
            print("⚠️  DRY RUN MODE - No trades will be executed\n")

        while True:
            try:
                command = input(">>> ").strip()

                if command.lower() in ['quit', 'exit', 'q']:
                    print("\nGoodbye!")
                    break

                if not command:
                    continue

                result = self.process_command(command)

                if result.get("success"):
                    print("\n✅ SUCCESS")
                else:
                    print(f"\n❌ ERROR: {result.get('error', 'Unknown error')}")

                print()

            except KeyboardInterrupt:
                print("\n\nInterrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Unexpected error: {e}\n")


def main():
    """Main entry point"""
    # Load environment variables
    load_dotenv()

    # Get configuration from environment
    anthropic_key = os.getenv("ANTHROPIC_API_KEY")
    poly_key = os.getenv("POLYMARKET_PRIVATE_KEY")
    poly_funder = os.getenv("POLYMARKET_FUNDER_ADDRESS")
    poly_sig_type = int(os.getenv("POLYMARKET_SIGNATURE_TYPE", "1"))
    max_bet = float(os.getenv("MAX_BET_AMOUNT", "1000"))

    # Validate configuration
    if not anthropic_key:
        print("Error: ANTHROPIC_API_KEY not set in .env file")
        sys.exit(1)

    # Check if running in dry-run mode
    dry_run = not (poly_key and poly_funder)

    if dry_run:
        print("\n⚠️  Running in DRY RUN mode (no Polymarket credentials found)")
        print("Set POLYMARKET_PRIVATE_KEY and POLYMARKET_FUNDER_ADDRESS to enable trading\n")

    # Initialize bot
    bot = PolymarketBot(
        anthropic_api_key=anthropic_key,
        polymarket_private_key=poly_key or "",
        polymarket_funder=poly_funder or "",
        polymarket_sig_type=poly_sig_type,
        dry_run=dry_run,
        max_bet_amount=max_bet
    )

    # Check if command provided as argument
    if len(sys.argv) > 1:
        command = " ".join(sys.argv[1:])
        result = bot.process_command(command)
        if not result.get("success"):
            sys.exit(1)
    else:
        # Interactive mode
        bot.interactive_mode()


if __name__ == "__main__":
    main()
