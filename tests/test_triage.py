import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from triage import classify

class TriageTests(unittest.TestCase):
    def case(self,**kw):
        result={"ticket_id":"T-1","affected_users":1,"printer_reachable":True,"queue_paused":False,"jobs_stuck":False,"test_page_prints":False}
        result.update(kw)
        return result
    def test_network_precedes_queue(self):
        self.assertEqual(classify(self.case(printer_reachable=False,jobs_stuck=True))["focus"],"network_or_device")
    def test_queue_and_client(self):
        self.assertEqual(classify(self.case(queue_paused=True))["focus"],"queue_or_spooler")
        self.assertEqual(classify(self.case(test_page_prints=True))["focus"],"client_or_application")
    def test_uncertainty_and_priority(self):
        result=classify(self.case(affected_users=12,printer_reachable=None))
        self.assertEqual(result["focus"],"insufficient_evidence")
        self.assertEqual(result["priority_hint"],"high")
    def test_rejects_bad_input(self):
        with self.assertRaises(ValueError):classify(self.case(affected_users=0))
        with self.assertRaises(ValueError):classify(self.case(queue_paused="yes"))
if __name__=="__main__": unittest.main()
