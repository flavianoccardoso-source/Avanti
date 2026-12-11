"""Checks of original demo behavior, including documented weaknesses."""
import unittest
from audit_demo import digest, can_execute, append, verify

class DemoTests(unittest.TestCase):
    def setUp(self):
        self.task = dict(id='demo', owner='human-demo', action='local', allowed_actions=['local'], data_class='synthetic', revision=1)
        self.approval = dict(actor='human-demo', decision='approve', task_hash=digest(self.task))

    def test_authorized(self):
        self.assertTrue(can_execute(self.task, self.approval))

    def test_revision(self):
        self.assertFalse(can_execute(dict(self.task, revision=2), self.approval))

    def test_missing_approval(self):
        self.assertFalse(can_execute(self.task, {}))

    def test_wrong_actor(self):
        self.assertFalse(can_execute(self.task, dict(self.approval, actor='agent')))

    def test_restricted(self):
        task = dict(self.task, data_class='private')
        self.assertFalse(can_execute(task, dict(self.approval, task_hash=digest(task))))

    def test_out_of_scope(self):
        task = dict(self.task, action='external')
        self.assertFalse(can_execute(task, dict(self.approval, task_hash=digest(task))))

    def test_chain_mutation(self):
        log = []
        append(log, {'kind':'a'}); append(log, {'kind':'b'})
        self.assertTrue(verify(log))
        log[0]['event']['kind'] = 'changed'
        self.assertFalse(verify(log))

    def test_known_limit_replay_is_accepted(self):
        # Passing this test demonstrates a weakness, not a safety property.
        self.assertTrue(can_execute(self.task, self.approval))
        self.assertTrue(can_execute(self.task, self.approval))

    def test_known_limit_truncation_is_accepted(self):
        log = []
        append(log, {'kind':'a'}); append(log, {'kind':'b'})
        self.assertTrue(verify(log[:-1]))

    def test_known_limit_recomputed_chain_is_accepted(self):
        log = []
        append(log, {'kind':'fabricated'})
        self.assertTrue(verify(log))

if __name__ == '__main__':
    unittest.main()
