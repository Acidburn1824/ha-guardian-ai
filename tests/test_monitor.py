import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest
spec = importlib.util.spec_from_file_location('monitor', Path(__file__).resolve().parents[1]/'custom_components/guardian_ai/monitor.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class Tests(unittest.TestCase):
    def test_findings(self):
        states = [SimpleNamespace(entity_id='light.a',state='unavailable',attributes={}),SimpleNamespace(entity_id='sensor.b',state='10',attributes={'device_class':'battery','unit_of_measurement':'%'}),SimpleNamespace(entity_id='automation.c',state='off',attributes={})]
        self.assertEqual(len(m.inspect_states(states)),3)
        self.assertEqual(len(m.inspect_states(states,['light.a'])),2)
    def test_normal(self):
        self.assertEqual(m.inspect_states([SimpleNamespace(entity_id='sensor.a',state='unknown',attributes={'device_class':'battery','unit_of_measurement':'%'})]),[])
    def test_binary_battery(self):
        self.assertEqual(m.inspect_states([SimpleNamespace(entity_id='binary_sensor.a',state='on',attributes={'device_class':'battery'})]),[])
    def test_custom_threshold(self):
        state = SimpleNamespace(entity_id='sensor.b',state='25',attributes={'device_class':'battery','unit_of_measurement':'%'})
        self.assertEqual(m.inspect_states([state], battery_threshold=20), [])
        self.assertEqual(len(m.inspect_states([state], battery_threshold=30)), 1)
if __name__ == '__main__': unittest.main()
