"""Numerical validation against pairwise inverse circuits and saved kernels."""
from dataclasses import asdict
import numpy as np
import torch
from src.uqkl.configuration import ExperimentConfig
from src.uqkl.quantum.kernel import setup_quantum_model,generate_kernel_matrix
from src.uqkl.objectives.cost import uqkl_cost
from src.uqkl.training.optimizer import train_model
from src.uqkl.experiments.suite import resolve, historical_index, write_json, ROOT

def validate(output):
    torch.set_num_threads(1);rows=[]
    for dtype in [torch.float32,torch.float64]:
        for q in [1,2,3,4]:
            c=ExperimentConfig(n_samples=8,n_qubits=q,layers=3,epochs=4,b_neighbors=2,weight_decay=.01)
            torch.manual_seed(2026+q);X=torch.randn(8,3,dtype=dtype);M=torch.cdist(X,X).square();B=torch.ones(8,8,dtype=dtype)-torch.eye(8,dtype=dtype)
            w=(.5*torch.randn(3,q,3,dtype=dtype)).requires_grad_();fast=setup_quantum_model(c);c.backend='pairs';reference=setup_quantum_model(c)
            r=uqkl_cost(w,X,M,B,c.gamma,reference);g=torch.autograd.grad(r[0],w)[0];f=uqkl_cost(w,X,M,B,c.gamma,fast);gf=torch.autograd.grad(f[0],w)[0]
            error=float((r[3]-f[3]).detach().abs().max());ge=float((g-gf).abs().max());tol=5e-5 if dtype==torch.float32 else 1e-10
            if error>tol or ge>tol:raise AssertionError((dtype,q,error,ge))
            wr,hr,kr=train_model(c,X,M,B,reference,'cpu');c.backend='state';wf,hf,kf=train_model(c,X,M,B,fast,'cpu')
            trajectory=float(np.max(np.abs(np.array(hr['loss'])-np.array(hf['loss']))))
            if trajectory>tol or hr['best_epoch']!=hf['best_epoch']:raise AssertionError('Training/checkpoint mismatch')
            rows.append(dict(dtype=str(dtype),qubits=q,kernel_max_error=error,gradient_max_error=ge,trajectory_loss_max_error=trajectory))
    plan={'historical_root':'results/uqkl_euc_geo_v1','pilot_root':'../poc/results/weight_decay_paired'}
    index=historical_index(plan);saved=[]
    for dataset in ['moons','circles','wine','breast_cancer','digits']:
        e=next(e for e in index if e['model']=='uqkl_geo' and e['config']['seed']==42 and e['config']['dataset_name']==dataset)
        a=np.load(e['folder']/'arrays.npz');c=ExperimentConfig(**e['config'])
        with torch.no_grad():K=generate_kernel_matrix(torch.tensor(a['X'],dtype=torch.float32),torch.tensor(a['weights']),setup_quantum_model(c)).numpy()
        error=float(np.max(np.abs(K-a['kernel'])))
        if error>5e-5:raise AssertionError('Saved checkpoint kernel mismatch')
        saved.append(dict(dataset=dataset,max_error=error,source=str(e['folder'])))
    report=dict(status='passed',synthetic_cases=rows,saved_checkpoints=saved);write_json(output,report);return report
