import mlflow
print(mlflow.get_tracking_uri())
print("\n")

mlflow.set_tracking_uri("http://localhost:5000")
print("printing new tracking uri scheme below")
print(mlflow.get_tracking_uri())
print("\n")

