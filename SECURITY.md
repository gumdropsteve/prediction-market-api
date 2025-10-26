# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

If you discover a security vulnerability, please send an email to the project maintainers with:

1. **Description** - What is the vulnerability?
2. **Impact** - What can an attacker do?
3. **Reproduction** - How can it be reproduced?
4. **Mitigation** - Do you have a suggested fix?

You should receive a response within 48 hours. If the issue is confirmed, we will:

1. Release a patch as soon as possible
2. Credit you in the release notes (unless you prefer to remain anonymous)
3. Publish a security advisory

## Security Best Practices

### For Users

1. **Never commit your `.env` file** - It contains your private keys
2. **Use environment variables** - Don't hardcode credentials
3. **Start with small bets** - Test with minimal funds first
4. **Keep dependencies updated** - Run `pip install --upgrade -r requirements.txt` regularly
5. **Use dry-run mode** - Test without real money when trying new features
6. **Verify markets manually** - Always double-check on polymarket.com before confirming
7. **Set MAX_BET_AMOUNT** - Limit your maximum bet as a safety net
8. **Use a dedicated wallet** - Don't use your main wallet with large balances
9. **Review confirmations** - Always read the confirmation prompt carefully
10. **Monitor your transactions** - Check PolygonScan for your trades

### For Developers

1. **Validate all inputs** - Never trust user input
2. **Use type hints** - Catch errors early
3. **Add confirmation prompts** - For destructive actions
4. **Sanitize error messages** - Don't leak sensitive info
5. **Rate limit API calls** - Respect API limits
6. **Use HTTPS only** - For all API calls
7. **Don't log secrets** - Be careful with debug output
8. **Follow principle of least privilege** - Only request necessary permissions

## Known Security Considerations

### Private Key Storage

- Private keys are stored in `.env` files locally
- Never store private keys in code
- Consider using hardware wallets for large amounts
- The bot requires the private key to sign transactions

### API Key Management

- Claude API keys and Polymarket API keys are sensitive
- Rotate API keys regularly
- Use separate keys for development and production
- Monitor API key usage for anomalies

### Smart Contract Risks

- Polymarket contracts are audited but all smart contracts carry risk
- Funds can be lost if the contract has bugs
- Always verify contract addresses on PolygonScan
- This bot does not deploy contracts, only interacts with existing ones

### Network Risks

- All transactions occur on Polygon network
- Network congestion can cause failed transactions
- Gas prices may vary
- RPC endpoints could be compromised (use trusted providers)

### Dependencies

- This project relies on third-party packages
- Dependencies may have vulnerabilities
- Regularly update dependencies
- Review dependency changelogs before updating

## Threat Model

### What This Bot Protects Against

- Accidental large bets (via MAX_BET_AMOUNT)
- Accidental execution (via confirmation prompts)
- Credential leakage (via .gitignore)
- API abuse (via error handling)

### What This Bot Does NOT Protect Against

- Compromised API keys (keep them secret!)
- Phishing attacks (verify you're using the real repo)
- Malicious forks (only use official repository)
- Market manipulation (this is just a trading interface)
- Financial loss from bad bets (you're responsible for your bets)
- Smart contract bugs (use at your own risk)

## Responsible Disclosure

We follow responsible disclosure practices:

1. **Report vulnerabilities privately** first
2. **Give maintainers time to fix** before public disclosure
3. **Coordinate disclosure** with maintainers
4. **Credit researchers** who report issues responsibly

Thank you for helping keep Polymarket NL Bot and its users safe!
