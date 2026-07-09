import os
import dataclasses
import matplotlib.pyplot as plt
import mlflow

class ExperimentTracker:
    def __init__(self):
        # Certifique-se de que a chamada esteja dentro de um `with mlflow.start_run():`
        if mlflow.active_run() is None:
            raise RuntimeError("ExperimentTracker must be used within an active mlflow run context.")
            
    def save_config(self, config):
        config_dict = dataclasses.asdict(config)
        mlflow.log_params(config_dict)
            
    def save_metrics(self, metrics):
        mlflow.log_metrics(metrics)
            
    def save_plot(self, fig, filename):
        mlflow.log_figure(fig, filename)
        plt.close(fig) # fechar a figura para liberar memória
        
    def save_numpy_array(self, arr, filename):
        import numpy as np
        temp_path = filename
        np.save(temp_path, arr)
        mlflow.log_artifact(temp_path)
        os.remove(temp_path)
