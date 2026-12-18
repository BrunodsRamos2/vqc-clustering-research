import tempfile
import unittest
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from src.article_analysis import holm, signed_rank, contrast, bootstrap_mean, top_runs, inference, write_table, MODELS, ABLATION


class ArticleAnalysisTests(unittest.TestCase):
    def test_holm_restores_order_and_controls_family(self):
        np.testing.assert_allclose(holm([.04,.001,.03]),[.06,.003,.06])
        with self.assertRaises(ValueError): holm([.01,np.nan])

    def test_signed_rank_exact_and_ties(self):
        diff=np.array([-1.,2.,3.,4.,5.])
        w,p,n=signed_rank(diff)
        expected=wilcoxon(diff,method='exact')
        self.assertEqual(w,expected.statistic)
        self.assertEqual(p,expected.pvalue)
        self.assertEqual(signed_rank(np.ones(10))[1],2/1024)
        self.assertEqual(signed_rank(np.zeros(10)),(0.,1.,0))
        self.assertEqual(signed_rank(np.array([0.,1.,-1.]))[1],1.)

    def test_pair_alignment_and_bootstrap(self):
        a=pd.Series([1.,2.,3.],index=[42,43,44]);b=a.copy()
        self.assertEqual(contrast(a,b)['p_raw'],1.)
        self.assertEqual(bootstrap_mean([3.,3.,3.]),(3.,3.))
        with self.assertRaises(ValueError): contrast(a,b.iloc[::-1])

    def test_tops_preserve_same_row_and_tie_rule(self):
        frame=pd.DataFrame(dict(dataset=['moons']*3,model=['one']*3,seed=[44,42,43],ari=[.8,.8,.7],nmi=[.9,.6,1.],time=[1.,2.,3.]))
        result=top_runs(frame).iloc[0]
        self.assertEqual((result.seed,result.nmi,result.time),(42,.6,2.))

    def test_inference_family_sizes_and_units(self):
        datasets=['moons','circles','blobs','varied','three_circles','pinwheel_2d']+[f'real{i}' for i in range(10)]
        bench=pd.DataFrame([dict(dataset=d,model=m,seed=s,ari=.02*i+.001*j+.0001*s) for i,d in enumerate(datasets) for j,m in enumerate(MODELS) for s in range(3)])
        abl=pd.DataFrame([dict(dataset=d,model=m,seed=s,ari=.01*j+.001*s) for d in datasets[:5] for j,m in enumerate(ABLATION) for s in range(10)])
        results=inference(bench,abl)
        self.assertEqual(results['benchmark_contrasts'].groupby('scope').size().tolist(),[11,11,11])
        self.assertEqual(len(results['ablation_contrasts']),30)
        self.assertTrue(results['ablation_contrasts'].n_pairs.eq(10).all())
        self.assertTrue(results['benchmark_contrasts'].query('scope == "all"').n_pairs.eq(16).all())
        self.assertEqual(len(results['nemenyi']),63)

    def test_tex_escapes_identifiers_and_preserves_numeric_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'test.tex'
            write_table(pd.DataFrame({'dataset':['breast_cancer'],'p':[.00000123]}),p,'ARI & NMI','tab:test')
            self.assertIn(r'breast\_cancer',p.read_text())
            self.assertIn(r'ARI \& NMI',p.read_text())
            self.assertEqual(pd.read_csv(p.with_suffix('.csv')).p[0],.00000123)

if __name__=='__main__': unittest.main()
