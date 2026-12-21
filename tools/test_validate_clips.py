import copy
import json
import unittest
from pathlib import Path
from validate_clips import validate


class ClipContractTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / 'references/TNEcNld_HFw_account-controls.clips.json'
        self.data = json.loads(path.read_text(encoding='utf-8'))

    def test_creator_millisecond_reference(self):
        self.assertEqual(validate(self.data, 16268), [])
        segments = self.data['clips'][0]['segments']
        self.assertAlmostEqual(sum(s['end'] - s['start'] for s in segments), 16.8)

    def test_combined_budget_even_if_each_segment_fits(self):
        c = self.data['clips'][0]
        c['segments'] = [dict(start=0, end=20, purpose='setup'), dict(start=100, end=120, purpose='payoff')]
        c['total_duration'] = 40
        self.assertTrue(any('combined' in e for e in validate(self.data)))

    def test_boundary_and_duration_mismatch(self):
        c = self.data['clips'][0]
        c['segments'][0]['start'] = -1
        self.assertTrue(validate(self.data))
        self.setUp()
        self.data['clips'][0]['total_duration'] = 16
        self.assertTrue(any('does not match' in e for e in validate(self.data)))

    def test_nonfinite_and_boolean_timestamps(self):
        for bad in [float('nan'), float('inf'), True, '344.5']:
            d = copy.deepcopy(self.data)
            d['clips'][0]['segments'][0]['start'] = bad
            self.assertTrue(validate(d))

    def test_source_bounds_and_duplicate_ids(self):
        self.assertTrue(any('source duration' in e for e in validate(self.data, 360)))
        self.data['clips'].append(copy.deepcopy(self.data['clips'][0]))
        self.assertTrue(any('duplicated' in e for e in validate(self.data)))

    def test_verification_contradiction(self):
        c = self.data['clips'][0]
        c['verification'] = 'verified'
        c['editor_notes'] = 'GAMEPLAY VERIFICATION REQUIRED'
        self.assertTrue(validate(self.data))

    def test_zero_candidates_is_a_valid_honest_result(self):
        self.data['clips'] = []
        self.assertEqual(validate(self.data), [])

    def test_legacy_format_does_not_silently_pass(self):
        self.assertTrue(validate(dict(source=dict(video_id='TNEcNld_HFw'), clips=[dict(source_segments=[])])))


if __name__ == '__main__':
    unittest.main()
