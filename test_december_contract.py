import unittest
from pathlib import Path
from unittest.mock import patch
import os,types,sys
import yaml
class Contract(unittest.TestCase):
    def test_invalid_question_fails_before_network(self):
        flow=yaml.safe_load(Path('flow.yaml').read_text())
        fake=types.SimpleNamespace(Kestra=types.SimpleNamespace(outputs=self.fail))
        with patch.dict(sys.modules,{'kestra':fake}), patch.dict(os.environ,{'JEV_THRESHOLD':'0.8','JEV_CONTENT':'fixture','JEV_QUESTION':'é'*2049}), patch('urllib.request.urlopen') as request:
            with self.assertRaisesRegex(ValueError,'Invalid question'):
                exec(flow['tasks'][0]['script'],{})
            request.assert_not_called()
