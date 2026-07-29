import mlflow

mlflow.set_experiment("demo1-experiment")

with mlflow.start_run():
    mlflow.log_param("name", "Sriram")
    mlflow.log_metric("score", 95)

print("Tracking completed!")
