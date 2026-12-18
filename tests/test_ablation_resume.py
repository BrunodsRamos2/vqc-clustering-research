import contextlib
import hashlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import pandas as pd
from scripts.run_ablation_study import main
from src.validation import validate_collection
from src.article_analysis import signed_rank


class ResumeTests(unittest.TestCase):
    def test_extend_without_rewriting_existing_runs(self):
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            output=Path(temp)/'ablation'
            common=['--datasets','moons','--n-samples','12','--epochs','1','--layers','1','--output-dir',str(output)]
            main(common+['--n-runs','1'])
            original={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in output.glob('runs/moons/*/*') if p.is_file()}
            from src.experiments import execute_run
            with patch('scripts.run_ablation_study.execute_run',wraps=execute_run) as execute:
                main(common+['--n-runs','3','--resume'])
                self.assertEqual(execute.call_count,12)
            self.assertEqual(validate_collection(output)['runs'],18)
            for p,digest in original.items(): self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),digest)
            with patch('scripts.run_ablation_study.execute_run') as execute:
                main(common+['--n-runs','3','--resume'])
                execute.assert_not_called()
            before=(output/'manifest.json').read_bytes()
            with self.assertRaises(ValueError): main(common+['--n-runs','4','--resume','--gamma','2'])
            self.assertEqual(before,(output/'manifest.json').read_bytes())

    def test_resume_after_failure_between_runs(self):
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            output=Path(temp)/'ablation'
            common=['--datasets','moons','--n-samples','12','--epochs','1','--layers','1','--output-dir',str(output)]
            main(common+['--n-runs','1'])
            from src.experiments import execute_run
            count=0
            def fail(*args,**kwargs):
                nonlocal count
                count+=1
                if count==3: raise RuntimeError('test interruption')
                return execute_run(*args,**kwargs)
            with patch('scripts.run_ablation_study.execute_run',side_effect=fail):
                with self.assertRaises(RuntimeError): main(common+['--n-runs','2','--resume'])
            with patch('scripts.run_ablation_study.execute_run',wraps=execute_run) as execute:
                main(common+['--n-runs','2','--resume'])
                self.assertEqual(execute.call_count,4)
            self.assertEqual(validate_collection(output)['runs'],12)

    def test_thirty_pair_exact_distribution(self):
        import numpy as np
        self.assertAlmostEqual(signed_rank(np.ones(30))[1],2/2**30,places=15)
        from scipy.stats import wilcoxon
        d=np.arange(1.,31.);d[::3]*=-1
        self.assertAlmostEqual(signed_rank(d)[1],wilcoxon(d,method='exact').pvalue,places=12)
