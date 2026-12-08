import argparse
import sys
import json
from core import process_network_policy

def main():
    parser = argparse.ArgumentParser(description="GitHub Actions Network Policy Validator")
    parser.add_argument("policy_file", type=str, help="Path to the network policy JSON file")
    args = parser.parse_args()

    try:
        with open(args.policy_file, 'r') as file:
            policy_json = file.read()
    except FileNotFoundError:
        print(json.dumps({"status": "error", "message": "File not found"}))
        sys.exit(1)
    except IOError:
        print(json.dumps({"status": "error", "message": "Error reading file"}))
        sys.exit(1)

    result = process_network_policy(policy_json)
    print(json.dumps(result))

if __name__ == "__main__":
    main()
