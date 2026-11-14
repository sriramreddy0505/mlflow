# Title
This project is intended to experiment AI/ML Stuff.

# TechStack
Excel, PowerBI, SQL, MLFlow

# Environment Setup
* Step 1: Open WSL Ubuntu and Check Python status 
```
python3 --version
```
* Step 2: Install Pip
```
sudo apt install python3-pip -y
```
* Step 3: Create virtual environment
```
python3 -m venv .venv

source .venv/bin/activate
```
* Step 4: Install mlflow
```
pip install mlflow
```
# Execution Flow
* Step 1: clone repo
```
git clone https://github.com/sriramreddy0505/MLFlow.git 

cd MLFlow
```
* Step 2: Run server
```
source .venv/bin/activate

mlflow ui
```
* Step 3: Push changes to GitHub  
```
git add .

git commit -m "message"

git push origin main
```
# References
https://platform.openai.com/home

https://developers.openai.com/

export OPENAI_API_KEY=""

local inspection : mlflow ui --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlruns --host localhost --port 5000

production: mlflow server --backend-store-uri postgresql://user:pass@host/db --default-artifact-root s3://my-bucket/mlflow --host 0.0.0.0 --port 5000

git config --global user.email "sriramreddy0505@gmail.com"

git config --global user.name "Sriram"
