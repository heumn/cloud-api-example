# Setup

```bash
# create your own copy of the environment variable
# edit .env and add BEARER_TOKEN & CHARGER_ID
cp .env.example .env

bash scripts/venv_create.sh
source .venv/bin/activate
```

# Running the examples
## **!!!!Not Working placeholder for oauth2!!!!**
`PYTHONPATH=src python3 ./examples/00_login_and_whoami.py`

## Simple API request to get the status of the charger 
`PYTHONPATH=src python3 ./examples/01_pure_api_request.py`

## OCPP API request with async reply fecthing, (OCPP GetConfiguration) 
`PYTHONPATH=src python3 ./examples/02_ocpp_request_with_polling.py`
