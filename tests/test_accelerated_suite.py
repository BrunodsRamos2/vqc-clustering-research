import json,tempfile,unittest
from pathlib import Path
from src.uqkl.experiments.suite import ROOT,make_tasks,historical_index,find_match,run,completed
from src.uqkl.quantum.kernel import setup_quantum_model,generate_kernel_matrix
from src.uqkl.quantum.reference import setup_quantum_model as pair_setup
from src.uqkl.configuration import ExperimentConfig
import torch

class AcceleratedSuiteTests(unittest.TestCase):
    def test_declared_counts(self):
        expected={'benchmark':(3360,3360),'ablation':(900,900),'weight_decay':(750,125),'gamma':(500,100),'neighbors':(400,100),'depth':(900,150)}
        index=None
        for block,(total,reused) in expected.items():
            plan=json.loads((ROOT/f'configs/experiments/{block}.json').read_text());tasks=make_tasks(plan)
            if index is None:index=historical_index(plan)
            self.assertEqual(len(tasks),total);self.assertEqual(sum(find_match(t,index) is not None for t in tasks),reused)
    def test_kernel_gradient_float32(self):
        c=ExperimentConfig(layers=2,n_qubits=2);torch.manual_seed(5);X=torch.randn(6,2);w=torch.randn(2,2,3,requires_grad=True)
        a=generate_kernel_matrix(X,w,setup_quantum_model(c));ga=torch.autograd.grad(a.sum(),w)[0]
        b=generate_kernel_matrix(X,w,pair_setup(c));gb=torch.autograd.grad(b.sum(),w)[0]
        torch.testing.assert_close(a,b,atol=1e-5,rtol=1e-5);torch.testing.assert_close(ga,gb,atol=1e-5,rtol=1e-5)
    def test_resume_and_corruption(self):
        plan=json.loads((ROOT/'configs/experiments/weight_decay.json').read_text());plan.update(datasets=['moons'],models=['uqkl_geo'],seeds=[47],overrides=dict(epochs=1,layers=1,n_samples=12),reuse=False)
        with tempfile.TemporaryDirectory() as temp:
            plan['output_root']=temp;r=run(plan);self.assertEqual(r['completed_runs'],1)
            task=make_tasks(plan)[0];folder=Path(temp)/'weight_decay/runs'/task['id'];before=(folder/'arrays.npz').read_bytes();run(plan);self.assertEqual(before,(folder/'arrays.npz').read_bytes())
            (folder/'metrics.json').write_text('{}')
            with self.assertRaisesRegex(ValueError,'checksum'):run(plan)
    def test_reuse_has_provenance(self):
        plan=json.loads((ROOT/'configs/experiments/weight_decay.json').read_text());plan.update(datasets=['circles'],models=['uqkl_geo'],seeds=[42])
        with tempfile.TemporaryDirectory() as temp:
            plan['output_root']=temp;run(plan);task=make_tasks(plan)[0];folder=Path(temp)/'weight_decay/runs'/task['id'];self.assertTrue(completed(folder,task));self.assertEqual(json.loads((folder/'commit.json').read_text())['origin']['kind'],'pilot')

    def test_audit_ignores_analysis_manifest(self):
        import subprocess,sys
        plan=json.loads((ROOT/'configs/experiments/weight_decay.json').read_text());plan.update(datasets=['moons'],models=['uqkl_geo'],seeds=[42])
        with tempfile.TemporaryDirectory() as temp:
            plan['output_root']=temp;run(plan)
            analysis=Path(temp)/'analysis';analysis.mkdir();(analysis/'manifest.json').write_text('{"status":"complete"}')
            result=subprocess.run([sys.executable,str(ROOT/'scripts/audit_results.py'),'--root',temp],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
