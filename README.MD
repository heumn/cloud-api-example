# API

## Introduction
This API allows a limited set of operations on Peblar charger:
- `Get Charger Info`  
Get information about the charger status.
- `Set Charging Profile`  
This follows the OCPP 1.6 - spec.: **OCPP-1.6 edition 2.pdf Chapter 5.16** [OCPP Download page](https://openchargealliance.org/my-oca/ocpp/) 
- `Clear Charging Profile`  
This follows the OCPP 1.6 - spec.: **OCPP-1.6 edition 2.pdf Chapter 5.5** [OCPP Dowload page](https://openchargealliance.org/my-oca/ocpp/)
- `Set Current Limit`  
This is a simplified version of the `Set Charging Profile` call with minimum set of fields to immediately change the current on a peblar charger.
- `Clear Current Limit`  
This is a simplified version of the `Clear Charging Profile` call with minimum set of fields to immediately clear the current on a peblar charger.
- `OcppCommandResult`  
Endpoint used to poll the results of a call made to the charger. More details below.

## Authentication
This API used OAUTH2 authentication.
To get a `Bearer Token`, `Refresh Token` and `Expiration Date`, the user needs the following information
- Username: <Charger-ID>
- Password: <Charger-PIN>
- OAUTH ClientID

For this examples they are set as environment variables, please check [.env.example](.env.example)

## Different types of API Calls
This API has 2 different types of calls:
- Calls to the API Database, these are simple calls and the reply will provide you with all the information.  
Applicable calls:
  - `Get Charger Info`
   
- Calls to Peblar Charger, these are async calls, and the reply will provide a token. This token can then be used as payload in `OcppCommandResult` call to fetch the reply from the charger once it is available.    
Applicable calls
  - `Set Charging Profile`
  - `Clear Charging Profile`
  - `Set Current Limit`
  - `Clear Current Limit`

## Endpoints
Endpoints are defined in [src/cloud_api_examples/api_spec.py](src/cloud_api_examples/api_spec.py)
Additionally a Swagger page is available with information about request and response payloads.

### `Get Charger Info`

**Response**
```json
{
  "id": "<CHARGER-ID>",
  "protocol": "OCPPJ16",
  "availability": "OPERATIVE",
  "status": "AVAILABLE",
  "subStatus": null,
  "aggregateStatus": "AVAILABLE",
  "aggregateSubStatus": null,
  "evses": [
    {
      "id": 68,
      "ocppEvseId": 1,
      "evseId": "1",
      "status": "AVAILABLE",
      "subStatus": null,
      "statusOverride": null,
      "connectors": [
        {
          "connectorId": 1,
          "maxAmp": 32,
          "phase": 3,
          "voltage": 230,
          "maxElectricPower": 22000,
          "chargingProtocol": null,
          "current": "AC",
          "connectorType": "C_TYPE_2",
          "status": "AVAILABLE",
          "subStatus": null,
          "availability": "OPERATIVE",
          "physicalReference": null,
          "errorCode": "NoError",
          "vendorErrorCode": null,
          "errorInfo": null,
          "lastStatusUpdate": "2026-01-21T12:38:55Z"
        }
      ],
      "availability": "OPERATIVE",
      "evseStatus": "ACTIVE",
      "lastStatusUpdate": "2026-01-21T12:38:55Z"
    }
  ],
  "attributes": {
    "vendorId": "Peblar",
    "model": "<CHARGER-MODEL>",
    "firmwareVersion": "<FW-ID>",
    "chargingStationSerialNumber": "<SN>"
  },
  "firstSeen": "2026-01-20T08:47:41.685+00:00",
  "lastSeen": "2026-01-23T09:49:01.389+00:00",
  "errorCode": null,
  "vendorErrorCode": null,
  "errorInfo": null,
  "lastStatusUpdate": "2026-01-22T13:23:49.941860Z"
}
```

### `Set Current Limit`
This call is under the hood a Set Current Profile call with the following fixed settings:
- "chargingProfilePurpose": "TxDefaultProfile" applies to all the current and future charging sessions
- Immediate effect (no schedule)
- Stack level: 10
- Unit Ampere

Payload example:
```json
{
    "evseId": 0,                 // Identifier of system / connector
                                 // 0 - applicable to all connectors
                                 // >0 - aplicable to the specified connetor Id
    "chargingProfileId": 0,      // ID of the profile, this needs to be stored to be properly removed if needed
    "limit": 12.1                // Float with Current in AMPERE
}
```

### `Clear Current Limit`
This call is under the hood a Clear Current Profile call with the following fixed settings:
- "chargingProfilePurpose": "TxDefaultProfile" applies to all the current and future charging sessions
- Stack level: 10

Payload example:
```json
{
    "evseId": 0,                 // Identifier of system / connector
                                 // 0 - applicable to all connectors
                                 // >0 - aplicable to the specified connetor Id
    "chargingProfileId": 0,      // ID of the profile, previously set
}   
```

### `OcppCommandResult`

**Result received**
Status is the OCPP status, thus can be: ACCEPTED / REJECTED / UNKOWN
```json
{
    "results": [
        {
            "chargingStationId": "<CHARGER-ID>",
            "commandResult": {
                "status": "ACCEPTED",
                "chargingStationId": {
                    "id": "<CHARGER-ID>"
                }
            },
            "resultTime": "2026-01-16T08:04:26.195031Z"
        }
    ],
    "commandTime": "2026-01-16T08:04:26.055926Z"
}
```

**Result not yet received**
```json
{
    "results": [
        {
            "chargingStationId": "<CHARGER-ID>",
            "commandResult": null,               // Null
            "resultTime": null                   // Null
        }
    ],
    "commandTime": "2026-01-19T14:51:16.335787Z"
}
```

# Setup the examples
```bash
# Create your own copy of the environment variable
# provide the information on the fields
cp .env.example .env

# Create a python virtual environment
bash scripts/venv_create.sh
source .venv/bin/activate
```

# Running the examples
## Simple API request to get the status of the charger 
`PYTHONPATH=src python3 ./examples/01_pure_api_request.py`
## OCPP API request with async reply fecthing, (Set Current Limit) 
`PYTHONPATH=src python3 ./examples/02_ocpp_request_with_polling.py`