import copy
import unittest
from pathlib import Path
from simulator import load_json, simulate

ROOT = Path(__file__).resolve().parents[1]

class SimulatorTests(unittest.TestCase):
    def setUp(self):
        self.scenario = load_json(ROOT / "examples/obstacle-and-stop.json")

    def test_reference_scenario(self):
        result = simulate(self.scenario)
        self.assertEqual(result["final_position"], {"x": 1, "y": 1})
        self.assertEqual([x["status"] for x in result["events"]],
                         ["blocked-boundary", "moved", "blocked-obstacle", "moved", "stopped", "ignored-after-stop"])
        self.assertTrue(result["stopped"])

    def test_determinism(self):
        self.assertEqual(simulate(self.scenario), simulate(copy.deepcopy(self.scenario)))

    def test_out_of_bounds_start(self):
        self.scenario["start"]["x"] = 4
        with self.assertRaises(ValueError):
            simulate(self.scenario)

    def test_out_of_bounds_obstacle(self):
        self.scenario["obstacles"][0]["y"] = 3
        with self.assertRaises(ValueError):
            simulate(self.scenario)

    def test_start_overlap(self):
        self.scenario["start"] = self.scenario["obstacles"][0]
        with self.assertRaises(ValueError):
            simulate(self.scenario)

    def test_reject_physical_mode(self):
        self.scenario["mode"] = "physical"
        with self.assertRaises(ValueError):
            simulate(self.scenario)

    def test_stop_first(self):
        self.scenario["commands"] = ["stop", "north"]
        self.assertEqual(simulate(self.scenario)["final_position"], self.scenario["start"])

    def test_empty_commands(self):
        self.scenario["commands"] = []
        self.assertEqual(simulate(self.scenario)["events"], [])

    def test_unknown_command(self):
        self.scenario["commands"] = ["unknown"]
        with self.assertRaises(ValueError):
            simulate(self.scenario)

if __name__ == "__main__":
    unittest.main()
