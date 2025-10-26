# Cross-market Prediction Placement Natural Language API
The vision for this repo is to have an API that can be spoken to like a bookie who wants to help you get free money.

# Current: Polymarket Natural Language Betting Bot

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

A CLI tool that lets you place bets on Polymarket using natural language commands powered by Claude AI.

## Features

- **Natural Language Interface** - Just say "Bet 50 on LSU now" instead of navigating UIs
- **Smart Market Discovery** - Automatically finds the right market based on your intent
- **Instant Execution** - Places orders directly on Polymarket's CLOB
- **Dry Run Mode** - Test without risking real funds

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Required configuration:
- `ANTHROPIC_API_KEY` - Your Claude API key from https://console.anthropic.com
- `POLYMARKET_PRIVATE_KEY` - Your Polygon wallet private key
- `POLYMARKET_FUNDER_ADDRESS` - Your Polymarket proxy wallet address
- `POLYMARKET_SIGNATURE_TYPE` - Your wallet type:
  - `0` = EOA (standard wallet)
  - `1` = Magic/Email wallet
  - `2` = Browser wallet (MetaMask, etc.)

#### Getting Your Polymarket Wallet Info

1. **Proxy Wallet Address**:
   - Go to https://polymarket.com and connect your wallet
   - Your proxy wallet address is shown in the top right
   - Or check your transaction history on PolygonScan for the proxy wallet creation

2. **Private Key**:
   - If using MetaMask: Account Details → Export Private Key
   - **Never share your private key!**

3. **Signature Type**:
   - Email/Magic login → `1`
   - MetaMask/Browser wallet → `2`
   - Standard EOA → `0`

### 3. Run the Bot

#### Interactive Mode
```bash
cd src
python main.py
```

#### Single Command Mode
```bash
cd src
python main.py "Bet 50 USDC on LSU now"
```

#### Dry Run Mode (Safe Testing)
Just don't set the Polymarket credentials in `.env` and the bot will run in dry-run mode:
```bash
cd src
python main.py
```

## Example Commands

```
Bet 50 USDC on LSU now
Put 100 on Texas A&M for the game happening right now
I want to bet 25 on the Lakers tonight
Bet 75 on Alabama to win
```

## How It Works

1. **Intent Parsing**: Claude AI extracts structured data from your natural language command
   - Team name
   - Bet amount
   - Time constraints
   - Sport type

2. **Market Discovery**: Queries Polymarket's Gamma API to find matching markets
   - Searches by team name
   - Filters by time (active games, upcoming, etc.)
   - Ranks by relevance and liquidity

3. **Trade Execution**: Places a market order via Polymarket's CLOB
   - Identifies the correct outcome token
   - Creates a signed order
   - Executes immediately (Fill-or-Kill)

## Project Structure

```
.
├── src/
│   ├── intent_parser.py      # Natural language parsing with Claude
│   ├── market_discovery.py   # Market search via Gamma API
│   ├── trade_executor.py     # Trade execution via CLOB
│   └── main.py               # CLI interface
├── requirements.txt          # Python dependencies
├── .env.example              # Environment template
└── README.md                 # This file
```

## Testing Individual Components

Each module can be tested independently:

```bash
# Test intent parser
cd src
python intent_parser.py

# Test market discovery
python market_discovery.py

# Test trade executor (requires credentials)
python trade_executor.py
```

## Security Notes

**Important Security Considerations:**

1. **Never commit your `.env` file** - It contains your private key
2. **Start with small amounts** - Test with minimal funds first
3. **Use dry-run mode** - Test without credentials to see how it works
4. **Verify markets** - Always check the market details before executing
5. **Keep software updated** - Regularly update dependencies

## API Limits

- **Anthropic API**: Check your usage at https://console.anthropic.com
- **Polymarket CLOB**: No official rate limits documented, but be reasonable

## Troubleshooting

### "No active markets found"
- The team name might not match exactly
- Try being more specific: "LSU Tigers" instead of "LSU"
- Check if markets are actually open on polymarket.com

### "Failed to execute trade"
- Check your USDC balance on Polygon
- Verify your proxy wallet address is correct
- Ensure you have enough for gas fees (~$0.01)

### "Invalid signature type"
- Double-check your `POLYMARKET_SIGNATURE_TYPE` setting
- Email wallets use `1`, browser wallets use `2`

## Contributing

Do open issues and submit PRs

## Disclaimer

This software is for martini purposes. Use at your own risk. The authors are not responsible for any financial losses incurred while using this tool. Always verify trades before execution and never bet more than you can afford to lose.

## Resources

- [Polymarket Documentation](https://docs.polymarket.com/)
- [Claude API Documentation](https://docs.anthropic.com/)
- [py-clob-client GitHub](https://github.com/Polymarket/py-clob-client)
