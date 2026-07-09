import itertools
import mlflow
from tqdm import tqdm
from src.config import ExperimentConfig
from src.experiment import run_experiment

def main():
    # Definição do Grid Search
    layers_list = [1, 3, 5]
    noise_list = [0.03, 0.05, 0.08]
    gamma_list = [0.1, 1.0, 10.0]
    
    # Datasets agora são dicionários, permitindo configs específicas!
    datasets = [
        # {"name": "pinwheel_2d", "n_clusters": 3, "pinwheel_arms": 3},
        # {"name": "pinwheel_3d", "n_clusters": 3, "pinwheel_arms": 3},
        # {"name": "moons", "n_clusters": 2},
        {"name": "circles", "n_clusters": 2},
    ]
    
    # ARI - Outras Metricas de Avaliacao externa
    # Cabo de guerra do custo composto
    # Datasets

    combinations = list(itertools.product(datasets, layers_list, noise_list, gamma_list))
    total_runs = len(combinations)
    
    print(f"Iniciando Grid Search com {total_runs} experimentos...")
    
    # Configura o nome do experimento no MLflow (agrupa as runs)
    mlflow.set_experiment("UMKL_Clustering_Sweep")
    
    for i, (ds_info, layers, noise, gamma) in enumerate(tqdm(combinations, desc="Grid Search")):
        dataset_name = ds_info["name"]
        n_clusters = ds_info.get("n_clusters", 3)
        arms = ds_info.get("pinwheel_arms", 3)
        
        print(f"\n--- Experimento {i+1}/{total_runs} ---")
        print(f"Dataset: {dataset_name} | Layers: {layers} | Noise: {noise} | Gamma: {gamma} | Clusters: {n_clusters}")
        
        config = ExperimentConfig(
            dataset_name=dataset_name,
            layers=layers,
            noise=noise,
            gamma=gamma,
            n_samples=200,
            n_clusters=n_clusters,
            pinwheel_arms=arms,
            epochs=200 # Épocas reduzidas para acelerar o teste de sweep
        )
        
        run_name = f"{dataset_name}_L{layers}_N{noise}_G{gamma}"
        
        with mlflow.start_run(run_name=run_name):
            try:
                run_experiment(config)
            except Exception as e:
                print(f"Erro na execução: {e}")
                mlflow.log_param("status", "FAILED")
                mlflow.log_param("error", str(e))

if __name__ == "__main__":
    main()
