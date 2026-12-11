"""Independent reproduction check: demo output must equal the archived reference.

Pins the 8 synthetic checks of audit_demo.py to evidence/original_results.json.
Adapted from the FOMENTO-004 independent test suite (test_audit_demo.py),
which also verified the same equality; this file keeps that pin in the public
tree so any future change to the demo is caught by CI.

Uses only the Python standard library (unittest, json, os, copy).
No network, no model calls, no external actions. Synthetic data only.
"""
import copy
import json
import os
import unittest

from audit_demo import append, can_execute, digest, verify

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def make_task(**overrides):
    task = {
        'id': 'demo-01',
        'owner': 'human-demo',
        'action': 'export-local',
        'allowed_actions': ['export-local'],
        'data_class': 'synthetic',
        'revision': 1,
    }
    task.update(overrides)
    return task


def make_approval(task, **overrides):
    approval = {
        'actor': 'human-demo',
        'decision': 'approve',
        'task_hash': digest(task),
    }
    approval.update(overrides)
    return approval


class TestReproduction(unittest.TestCase):
    """The demo reproduces evidence/original_results.json exactly."""

    def test_demo_output_matches_archived_reference(self):
        task = make_task()
        approval = make_approval(task)
        log = []
        append(log, {'type': 'synthetic_task', 'task_hash': digest(task)})
        append(log, {'type': 'gate', 'allowed': can_execute(task, approval)})
        tampered = copy.deepcopy(log)
        tampered[0]['event']['type'] = 'modified'
        checks = {
            'valid approval': can_execute(task, approval),
            'missing approval denied': not can_execute(task, {}),
            'changed task denied': not can_execute(make_task(revision=2), approval),
            'wrong actor denied': not can_execute(task, make_approval(task, actor='agent')),
            'restricted data denied': not can_execute(
                make_task(data_class='private'),
                make_approval(make_task(data_class='private'))),
            'out-of-scope denied': not can_execute(
                make_task(action='send-email'),
                make_approval(make_task(action='send-email'))),
            'chain verifies': verify(log),
            'tampering detected': not verify(tampered),
        }
        with open(os.path.join(ROOT, 'evidence', 'original_results.json'), encoding='utf-8') as fh:
            reference = json.load(fh)
        self.assertEqual(checks, reference)
        self.assertTrue(all(checks.values()))


if __name__ == '__main__':
    unittest.main(verbosity=2)
