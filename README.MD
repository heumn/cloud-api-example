# Setup

```bash
# create your own copy of the environment variable
# provide the information on the fields
cp .env.example .env

bash scripts/venv_create.sh
source .venv/bin/activate
```

# Running the examples

## Simple API request to get the status of the charger 
`PYTHONPATH=src python3 ./examples/01_pure_api_request.py`

## OCPP API request with async reply fecthing, (Set Current Limit) 
`PYTHONPATH=src python3 ./examples/02_ocpp_request_with_polling.py`
