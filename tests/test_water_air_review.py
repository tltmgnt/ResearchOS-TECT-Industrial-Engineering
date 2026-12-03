import unittest
from researchos.water_air_review import acoustic_check, review_observations, register_review
from researchos.core import Store

class WaterAirReviewTests(unittest.TestCase):
    def test_acoustics(self):
        self.assertEqual(acoustic_check(1000, 1500, 2.25e9, .01)["status"], "PASS")
        self.assertEqual(acoustic_check(1000, 1000, 2.25e9, .01)["status"], "FAIL")
        self.assertFalse(acoustic_check(1000, 1500, 2.25e9, .01)["experimental_validation_established"])

    def test_invalid_inputs(self):
        for value in (True, 0, -1, float("nan"), float("inf"), "1000"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                acoustic_check(value, 1500, 2.25e9, .01)
        with self.assertRaises(ValueError):
            acoustic_check(1000, 1500, 2.25e9, 1)

    def test_inventory(self):
        r = {"domain":"fragmentation","source":"fixture","method":"image review","source_group":"one"}
        result = review_observations([r, r])
        self.assertEqual(result["fragmentation"]["declared_source_groups"], ["one"])
        self.assertEqual(result["chemistry"]["status"], "MISSING")
        self.assertFalse(result["fragmentation"]["independent_validation_established"])
        with self.assertRaises(ValueError):
            review_observations([{"domain":"chemistry"}])

    def test_no_promotion(self):
        store = Store(":memory:")
        try:
            r = {"domain":"chemistry","source":"fixture","method":"declared observation","source_group":"one"}
            report = register_review(store, acoustic_check(1000,1500,2.25e9,.01), review_observations([r]))
            self.assertEqual(report["claim"]["claim"]["state"], "UNVERIFIED")
            self.assertFalse(report["scientific_validation_established"])
            self.assertEqual(report["claim"]["claim"]["checks"], [])
        finally:
            store.close()

if __name__ == "__main__":
    unittest.main()
