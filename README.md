# Title
This project is intended to experiment AI/ML Stuff.

* Step 1: Environment Setup
```
sudo apt update

sudo apt install python3-pip -y

python3 -m venv .venv

source .venv/bin/activate

pip install mlflow
```

* Step 2: Execution Flow
```
git clone https://github.com/sriramreddy0505/mlflow.git 

cd mlflow

source .venv/bin/activate

mlflow ui

* Step 3: Push changes to GitHub  

git add .

git commit -m "message"

git push origin main
```

# References
https://platform.openai.com/home

https://developers.openai.com/

export OPENAI_API_KEY=""

# local inspection
```
mlflow ui --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns --host localhost --port 5000
```

# production
```
mlflow server --backend-store-uri postgresql://user:pass@host/db --default-artifact-root s3://my-bucket/mlflow --host 0.0.0.0 --port 5000
```