# GitHub Actions Network Policy Validator

## Quickstart

1. **Install the CLI tool:**
   ```bash
   git clone https://github.com/PabloIan92/github-actions-network-policy-validator.git
   cd github-actions-network-policy-validator
   ```

2. **Create a network policy JSON file:**
   ```json
   [
       {"destination": "http://example.com", "ports": [80]},
       {"destination": "https://192.168.1.1", "ports": [443]}
   ]
   ```

3. **Run the CLI tool:**
   ```bash
   python3 cli.py path/to/network_policy.json
   ```

## Sample JSON Output

**Success:**
```json
{"status": "success", "message": "All network policies are valid"}
```

**Error:**
```json
{"status": "error", "errors": ["Invalid IP address or domain: 256.256.256.256"]}
```

## Pricing Tiers

- **One-Time Purchase:** $49 (CLI + GitHub Action, MIT source, perpetual updates)

## Support & Issues

Open an issue at [github.com/PabloIan92/github-actions-network-policy-validator/issues](https://github.com/PabloIan92/github-actions-network-policy-validator/issues).

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
