"""
Script para validação cruzada e reprodução da Tabela 1 do Paper:
'Average convergence epochs and early stopping activation rates across benchmark dataset categories'.
Gera os números consolidados por categoria e por dataset a partir de results/statistical_benchmark/raw_data/runs_metrics_raw.csv.
"""

import os
import pandas as pd
import numpy as np

def generate_table1_early_stopping_summary():
    csv_path = os.path.join(os.path.dirname(__file__), '..', 'results', 'statistical_benchmark', 'raw_data', 'runs_metrics_raw.csv')
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Arquivo CSV não encontrado em: {csv_path}")

    df = pd.read_csv(csv_path)
    
    # Modelos quânticos avaliados
    q_geo = df[df['model'] == 'uqvl_ka_geodesic']
    q_euc = df[df['model'] == 'quantum_euclidean']

    synthetic_datasets = ['moons', 'circles', 'three_circles', 'pinwheel_2d', 'blobs', 'varied']
    
    def calculate_category_stats(model_df):
        syn = model_df[model_df['dataset'].isin(synthetic_datasets)]
        real = model_df[~model_df['dataset'].isin(synthetic_datasets)]
        
        return {
            'Synthetic': {
                'mean': syn['stopped_epoch'].mean(),
                'std': syn['stopped_epoch'].std(),
                'early_stop_rate': (syn['stopped_epoch'] < 200).mean() * 100,
                'count': len(syn)
            },
            'Real': {
                'mean': real['stopped_epoch'].mean(),
                'std': real['stopped_epoch'].std(),
                'early_stop_rate': (real['stopped_epoch'] < 200).mean() * 100,
                'count': len(real)
            },
            'Overall': {
                'mean': model_df['stopped_epoch'].mean(),
                'std': model_df['stopped_epoch'].std(),
                'early_stop_rate': (model_df['stopped_epoch'] < 200).mean() * 100,
                'count': len(model_df)
            }
        }

    geo_stats = calculate_category_stats(q_geo)
    euc_stats = calculate_category_stats(q_euc)

    table_data = [
        {
            'Category': 'Synthetic Manifolds (6 Datasets)',
            'UQKL-Geo Epochs (mean +/- std)': f"{geo_stats['Synthetic']['mean']:.1f} +/- {geo_stats['Synthetic']['std']:.1f}",
            'UQKL-Geo Early Stop (%)': f"{geo_stats['Synthetic']['early_stop_rate']:.1f}%",
            'UQKL-Euc Epochs (mean +/- std)': f"{euc_stats['Synthetic']['mean']:.1f} +/- {euc_stats['Synthetic']['std']:.1f}",
            'UQKL-Euc Early Stop (%)': f"{euc_stats['Synthetic']['early_stop_rate']:.1f}%",
        },
        {
            'Category': 'Real-World Benchmarks (10 Datasets)',
            'UQKL-Geo Epochs (mean +/- std)': f"{geo_stats['Real']['mean']:.1f} +/- {geo_stats['Real']['std']:.1f}",
            'UQKL-Geo Early Stop (%)': f"{geo_stats['Real']['early_stop_rate']:.1f}%",
            'UQKL-Euc Epochs (mean +/- std)': f"{euc_stats['Real']['mean']:.1f} +/- {euc_stats['Real']['std']:.1f}",
            'UQKL-Euc Early Stop (%)': f"{euc_stats['Real']['early_stop_rate']:.1f}%",
        },
        {
            'Category': 'Overall Benchmark (16 Datasets)',
            'UQKL-Geo Epochs (mean +/- std)': f"{geo_stats['Overall']['mean']:.1f} +/- {geo_stats['Overall']['std']:.1f}",
            'UQKL-Geo Early Stop (%)': f"{geo_stats['Overall']['early_stop_rate']:.1f}%",
            'UQKL-Euc Epochs (mean +/- std)': f"{euc_stats['Overall']['mean']:.1f} +/- {euc_stats['Overall']['std']:.1f}",
            'UQKL-Euc Early Stop (%)': f"{euc_stats['Overall']['early_stop_rate']:.1f}%",
        }
    ]

    summary_df = pd.DataFrame(table_data)
    print("==========================================================================================")
    print(" TABELA 1 DO PAPER: AVERAGE CONVERGENCE EPOCHS AND EARLY STOPPING ACTIVATION RATES")
    print("==========================================================================================")
    print(summary_df.to_string(index=False))
    print("==========================================================================================\n")

    return summary_df

if __name__ == '__main__':
    generate_table1_early_stopping_summary()

