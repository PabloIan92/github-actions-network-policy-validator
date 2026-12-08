import unittest
from core import process_network_policy

class TestNetworkPolicyValidator(unittest.TestCase):

    def test_valid_policy(self):
        policy_json = '''
        [
            {"destination": "http://example.com", "ports": [80]},
            {"destination": "https://192.168.1.1", "ports": [443]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertEqual(result, {"status": "success", "message": "All network policies are valid"})

    def test_invalid_json(self):
        policy_json = '''
        [
            {"destination": "http://example.com", "ports": [80]
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertEqual(result, {"status": "error", "message": "Invalid JSON format"})

    def test_missing_destination(self):
        policy_json = '''
        [
            {"ports": [80]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Missing 'destination' in entry", result["errors"][0])

    def test_invalid_url_scheme(self):
        policy_json = '''
        [
            {"destination": "ftp://example.com", "ports": [80]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Unsupported URL scheme in destination", result["errors"][0])

    def test_invalid_ip(self):
        policy_json = '''
        [
            {"destination": "http://256.256.256.256", "ports": [80]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Invalid IP address or domain", result["errors"][0])

    def test_invalid_domain(self):
        policy_json = '''
        [
            {"destination": "http://invalid-.com", "ports": [80]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Invalid IP address or domain", result["errors"][0])

    def test_unresolvable_domain(self):
        policy_json = '''
        [
            {"destination": "http://nonexistentdomain1234567890.com", "ports": [80]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Could not resolve domain", result["errors"][0])

    def test_invalid_port(self):
        policy_json = '''
        [
            {"destination": "http://example.com", "ports": [65536]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Invalid port number", result["errors"][0])

    def test_missing_ports(self):
        policy_json = '''
        [
            {"destination": "http://example.com"}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Missing 'ports' in entry", result["errors"][0])

    def test_non_list_ports(self):
        policy_json = '''
        [
            {"destination": "http://example.com", "ports": 80}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("'ports' should be a list in entry", result["errors"][0])

    def test_numeric_tld_rejected(self):
        policy_json = '''
        [
            {"destination": "http://example.123", "ports": [80]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Invalid IP address or domain", result["errors"][0])

    def test_boolean_port_rejected(self):
        policy_json = '''
        [
            {"destination": "https://192.168.1.1", "ports": [true]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertIn("Invalid port number", result["errors"][0])

    def test_non_list_policy_rejected(self):
        policy_json = '{"destination": "https://192.168.1.1", "ports": [443]}'
        result = process_network_policy(policy_json)
        self.assertEqual(result["status"], "error")
        self.assertIn("list", result["errors"][0])

    def test_valid_ipv6_destination(self):
        policy_json = '''
        [
            {"destination": "https://[2001:db8::1]", "ports": [443]}
        ]
        '''
        result = process_network_policy(policy_json)
        self.assertEqual(result, {"status": "success", "message": "All network policies are valid"})

if __name__ == '__main__':
    unittest.main()
