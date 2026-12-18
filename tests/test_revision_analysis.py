import unittest
import numpy as np
import torch
from scripts.analyze_revision import graph_diagnostics, objective_metrics
from scripts.run_revision_experiments import imputed_distances

class RevisionAnalysisTests(unittest.TestCase):
    def test_disconnected_convention_and_normalization(self):
        X=np.array([[0.,0.],[1.,0.],[10.,0.],[11.,0.]])
        y=np.array([0,0,1,1]);stats,M,_,_=graph_diagnostics(X,y,1)
        self.assertEqual(stats['graph_components'],2)
        self.assertEqual(stats['component_class_ari'],1.)
        self.assertAlmostEqual(stats['disconnected_pair_fraction'],2/3)
        self.assertEqual(M[0,2],4.)
        for factor in [1,2,4]:
            changed,fraction=imputed_distances(X,1,factor)
            self.assertEqual(changed[0,2],factor**2)
            self.assertEqual(changed[0,1],1.)
            self.assertAlmostEqual(fraction,2/3)
            self.assertEqual((changed/changed.max())[0,2],1.)

    def test_connected_graph_has_no_convention_effect(self):
        X=np.array([[0.,0.],[1.,0.],[2.,0.]])
        a,fa=imputed_distances(X,2,1);b,fb=imputed_distances(X,2,4)
        np.testing.assert_array_equal(a,b)
        self.assertEqual(fa,0.);self.assertEqual(fb,0.)

    def test_numpy_checkpoint_metrics_match_shared_objective(self):
        X=np.array([[0.,0.],[1.,0.],[0.,2.]])
        K=np.array([[1.,.5,.2],[.5,1.,.3],[.2,.3,1.]])
        M=np.array([[0.,1.,4.],[1.,0.,5.],[4.,5.,0.]])
        B=np.array([[0.,1.,0.],[1.,0.,0.],[1.,0.,0.]])
        from src.uqkl.objectives.cost import uqkl_cost
        class Fixed:
            def kernel(self,x,w):return torch.tensor(K)
        full,rec,dist,_=uqkl_cost(torch.zeros(1),torch.tensor(X),torch.tensor(M),torch.tensor(B),1.,Fixed())
        metrics=objective_metrics(X,K,M,B)
        self.assertAlmostEqual(metrics['rec'],float(rec),places=12)
        self.assertAlmostEqual(metrics['dist_unweighted'],float(dist),places=12)
        self.assertAlmostEqual(float(full),metrics['rec']+metrics['dist_unweighted'],places=12)

if __name__=='__main__':unittest.main()
