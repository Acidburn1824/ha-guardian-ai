import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest
spec = importlib.util.spec_from_file_location("watch", Path(__file__).resolve().parents[1]/"custom_components/guardian_ai/watch.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def state(eid, value, unit=None):
    return SimpleNamespace(entity_id=eid,state=value,attributes={"unit_of_measurement":unit})

class WatchTests(unittest.TestCase):
    def test_missing_and_excluded(self):
        f,_=m.inspect_watch([], {"sensor.b"}, {"expected_entities":["sensor.a","sensor.b"]}, {})
        self.assertEqual([x["entity"] for x in f],["sensor.a"])
    def test_resource_and_overlap(self):
        f,_=m.inspect_watch([state("sensor.cpu","95","%"),state("switch.a","on"),state("switch.b","on")],set(),{"resource_entities":["sensor.cpu"],"exclusive_entities":["switch.a","switch.b"]},{})
        self.assertEqual([x["type"] for x in f],["resource_high","exclusive_overlap","exclusive_overlap"])
    def test_learning(self):
        f,s=m.inspect_watch([state("sensor.a","30","C")],set(),{"learning_entities":["sensor.a"]},{"sensor.a":{"unit":"C","values":[20]*24}})
        self.assertEqual(f[0]["type"],"unusual_reading")
        self.assertEqual(len(s["sensor.a"]["values"]),25)
    def test_invalid_and_unit_change(self):
        f,s=m.inspect_watch([state("sensor.a","nan","F")],set(),{"learning_entities":["sensor.a"]},{"sensor.a":{"unit":"C","values":[20]*24}})
        self.assertEqual(f,[])
        self.assertEqual(s["sensor.a"]["values"],[])
