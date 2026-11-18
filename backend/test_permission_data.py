
import unittest

from permission_data import (
    get_permission,
    analyse_permissions,
    assess_permission_risk,
    analyse_permission_combinations
)


class TestPermissionWise(unittest.TestCase):

    # Test 1: Known permission lookup
    def test_known_permission(self):

        result = get_permission("CAMERA")

        self.assertIsNotNone(result)
        self.assertEqual(result["name"], "Camera")

    # Test 2: Unknown permission lookup
    def test_unknown_permission(self):

        result = get_permission("UNKNOWN_PERMISSION")

        self.assertIsNone(result)

    # Test 3: Duplicate permission detection
    def test_duplicate_detection(self):

        results, unknown, duplicates = analyse_permissions(
            ["CAMERA", "CAMERA", "RECORD_AUDIO"]
        )

        self.assertEqual(len(results), 2)
        self.assertEqual(len(duplicates), 1)
        self.assertEqual(duplicates[0], "CAMERA")
        self.assertEqual(len(unknown), 0)

    # Test 4: Individual risk assessment
    def test_risk_assessment(self):

        result = assess_permission_risk("CAMERA")

        self.assertEqual(result["risk_level"], "High")
        self.assertIn("reason", result)
        self.assertIn("source", result)
    
    def test_expected_app_context(self):
        result = assess_permission_risk("CAMERA", "photography")
        self.assertEqual(result["context_status"], "Expected")

    def test_unexpected_app_context(self):
        result = assess_permission_risk("CAMERA", "calculator")
        self.assertEqual(result["context_status"], "Unexpected")

    def test_unknown_app_category(self):
        result = assess_permission_risk("CAMERA", "unknown_category")
        self.assertEqual(result["context_status"], "Unknown Category")


    # Test 5: Combination detection
    def test_combination_detection(self):

        results = analyse_permission_combinations(
            ["CAMERA", "RECORD_AUDIO"]
        )

        self.assertEqual(len(results), 1)

        self.assertEqual(
            results[0]["title"],
            "Audio-Visual Information Exposure"
        )

    # Test 6: No matching combination
    def test_no_combination(self):

        results = analyse_permission_combinations(
            ["POST_NOTIFICATIONS"]
        )

        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
