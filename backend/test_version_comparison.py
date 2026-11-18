
# -----------------------------------------
# PERMISSIONWISE
# VERSION COMPARISON TEST SUITE
# -----------------------------------------

import unittest

from permission_data import compare_app_versions


class TestVersionComparison(unittest.TestCase):

    # Test 1: Added, removed and unchanged permissions

    def test_permission_changes(self):

        result = compare_app_versions(
            ["CAMERA", "READ_CONTACTS"],
            ["CAMERA", "ACCESS_FINE_LOCATION", "RECORD_AUDIO"]
        )

        self.assertEqual(
            result["added_permissions"],
            ["ACCESS_FINE_LOCATION", "RECORD_AUDIO"]
        )

        self.assertEqual(
            result["removed_permissions"],
            ["READ_CONTACTS"]
        )

        self.assertEqual(
            result["unchanged_permissions"],
            ["CAMERA"]
        )

    # Test 2: Identical versions

    def test_identical_versions(self):

        result = compare_app_versions(
            ["CAMERA", "RECORD_AUDIO"],
            ["CAMERA", "RECORD_AUDIO"]
        )

        self.assertEqual(result["added_permissions"], [])
        self.assertEqual(result["removed_permissions"], [])

        self.assertEqual(
            result["unchanged_permissions"],
            ["CAMERA", "RECORD_AUDIO"]
        )

    # Test 3: Empty permission lists

    def test_empty_versions(self):

        result = compare_app_versions([], [])

        self.assertEqual(result["added_permissions"], [])
        self.assertEqual(result["removed_permissions"], [])
        self.assertEqual(result["unchanged_permissions"], [])

        self.assertEqual(result["summary"]["total_version_1"], 0)
        self.assertEqual(result["summary"]["total_version_2"], 0)

    # Test 4: Only added permissions

    def test_only_added_permissions(self):

        result = compare_app_versions(
            [],
            ["CAMERA", "READ_CONTACTS"]
        )

        self.assertEqual(
            result["added_permissions"],
            ["CAMERA", "READ_CONTACTS"]
        )

        self.assertEqual(result["removed_permissions"], [])

    # Test 5: Only removed permissions

    def test_only_removed_permissions(self):

        result = compare_app_versions(
            ["CAMERA", "READ_CONTACTS"],
            []
        )

        self.assertEqual(
            result["removed_permissions"],
            ["CAMERA", "READ_CONTACTS"]
        )

        self.assertEqual(result["added_permissions"], [])

    # Test 6: Unknown permission detection

    def test_unknown_permission(self):

        result = compare_app_versions(
            ["CAMERA"],
            ["CAMERA", "UNKNOWN_PERMISSION"]
        )

        self.assertEqual(
            result["added_permissions"],
            ["UNKNOWN_PERMISSION"]
        )

        unknown_details = result["added_permission_details"]

        self.assertEqual(unknown_details[0]["status"], "Unknown")


if __name__ == "__main__":
    unittest.main()
