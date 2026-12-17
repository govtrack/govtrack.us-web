"""Retired committee members must not abort membership parsing."""

import unittest

from parser.committee_member_ids import (
    build_person_id_map,
    partition_committee_members,
)


class CommitteeMemberIdTests(unittest.TestCase):
    def test_skips_thomas_id_missing_from_legislators_current(self):
        legislators = [
            {
                "id": {
                    "bioguide": "A000001",
                    "thomas": "00001",
                    "govtrack": 400001,
                }
            }
        ]
        person_id_map = build_person_id_map(legislators)
        members = [
            {"thomas": "00001", "name": "Current Member", "title": "Chair"},
            {"thomas": "00021", "name": "Retired Member"},
            {"bioguide": "A000001", "name": "Current Member Again"},
        ]

        resolved, skipped = partition_committee_members(members, person_id_map)

        self.assertEqual(
            [item[0]["name"] for item in resolved],
            ["Current Member", "Current Member Again"],
        )
        self.assertEqual([item[1] for item in resolved], [400001, 400001])
        self.assertEqual([item["name"] for item in skipped], ["Retired Member"])

    def test_skips_bioguide_missing_from_legislators_current(self):
        person_id_map = build_person_id_map(
            [{"id": {"bioguide": "S000001", "govtrack": 400002}}]
        )

        resolved, skipped = partition_committee_members(
            [
                {"bioguide": "S000001", "name": "Serving"},
                {"bioguide": "R000999", "name": "Retired"},
            ],
            person_id_map,
        )

        self.assertEqual([item[0]["name"] for item in resolved], ["Serving"])
        self.assertEqual(resolved[0][1], 400002)
        self.assertEqual([item["bioguide"] for item in skipped], ["R000999"])


if __name__ == "__main__":
    unittest.main()
