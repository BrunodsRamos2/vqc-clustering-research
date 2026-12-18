import unittest
from dataclasses import replace
import numpy as np
import torch
from sklearn.metrics.pairwise import rbf_kernel
from src.uqkl.baselines.mlp_kernel import MLPKernel
from src.uqkl.configuration import ExperimentConfig
from src.uqkl.objectives.cost import uqkl_cost
from src.uqkl.training.optimizer import train_model


class ClassicalControlTests(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)
        self.X = torch.tensor([[-1.,.1],[-.6,.3],[.6,-.2],[1.,.1]],dtype=torch.float64)
        self.M = (self.X[:,None,:]-self.X[None,:,:]).square().sum(-1)
        self.B = torch.tensor([[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]],dtype=torch.float64)
        self.kernel=MLPKernel(2,60)
        self.w=self.kernel.initial_weights(42,torch.float64).requires_grad_()

    def test_kernel_matches_gaussian_and_is_psd(self):
        z=self.kernel.embedding(self.X,self.w).detach().numpy()
        K=self.kernel.kernel(self.X,self.w).detach().numpy()
        np.testing.assert_allclose(K,rbf_kernel(z,gamma=.5),atol=1e-14)
        np.testing.assert_array_equal(np.diag(K),np.ones(4))
        self.assertGreaterEqual(np.linalg.eigvalsh(K).min(),-1e-12)
        self.assertEqual(self.kernel.n_parameters,60)

    def test_objective_targets_original_inputs_and_gradient(self):
        loss,rec,dist,K=uqkl_cost(self.w,self.X,self.M,self.B,.7,self.kernel)
        W=self.B*K/(self.B.mul(K).sum(1,keepdim=True)+1e-8)
        torch.testing.assert_close(rec,(self.X-W@self.X).square().sum(1).mean())
        torch.testing.assert_close(dist,.7*(K*self.M/(self.M.max()+1e-8)).mean())
        self.assertTrue(torch.autograd.gradcheck(lambda w:uqkl_cost(w,self.X,self.M,self.B,.7,self.kernel)[0],(self.w,)))

    def test_initializer_checkpoint_and_untrained_pairing(self):
        c=ExperimentConfig(n_samples=4,n_qubits=2,use_pca=False,epochs=4,b_neighbors=1,use_early_stopping=False)
        w,h,K=train_model(c,self.X,self.M,self.B,self.kernel,'cpu',initial_weights=self.w)
        self.assertTrue(torch.equal(h['initial_weights'],self.w.detach()))
        losses=[h['initial_state']['loss'],*h['loss']]
        self.assertEqual(h['best_epoch'],int(np.argmin(losses)))
        self.assertAlmostEqual(float(uqkl_cost(w,self.X,self.M,self.B,1,self.kernel)[0]),min(losses),places=12)
        u,hu,Ku=train_model(replace(c,cost_mode='untrained'),self.X,self.M,self.B,self.kernel,'cpu',initial_weights=self.w)
        self.assertTrue(torch.equal(u,self.w.detach()))
        self.assertEqual(hu['loss'],[])
        torch.testing.assert_close(Ku,self.kernel.kernel(self.X,self.w))
        torch.testing.assert_close(K,self.kernel.kernel(self.X,w))


if __name__=='__main__':unittest.main()
