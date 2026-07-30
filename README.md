# Title
This project is intended to experiment AI/ML Stuff.

* Step 1: Environment Setup
```
sudo apt update

sudo apt install python3-pip -y

sudo apt install python3-venv -y

source venv/bin/activate
python3 -m venv ~/venvs/mlflow
source ~/venvs/mlflow/bin/activate
```

* Step 2: Setup MLFlow
```
pip install mlflow
```

* Step 3: Execution Flow
```
git config --global user.email "sriramreddy0505@gmail.com"
git config --global user.name "Sriram"

git clone https://github.com/sriramreddy0505/mlflow.git 

cd mlflow

source ~/venvs/mlflow/bin/activate

mlflow ui

git add .

git commit -m "message"

git push origin main
```

# References
https://platform.openai.com/home

https://developers.openai.com/

export OPENAI_API_KEY=""