from dotenv import load_dotenv
import os

from cloud_api_examples.config import load_settings
from cloud_api_examples.client import CloudApiClient
from cloud_api_examples.api_spec import ApiEndpoints


def main():
    load_dotenv()
    client = CloudApiClient(
        load_settings(), username=os.environ["OAUTH2_USER"], password=os.environ["OAUTH2_PASS"])
    # OCPP Call example to set limited charging profile
    submit_path = ApiEndpoints.SetCurrentLimit.value
    # Provide a valid payload for the command
    ocpp_payload = {"evseId": 0, "chargingProfileId": 0, "limit": 12.1}

    # Provide a template where to fetch theresults from
    reply_path_template = ApiEndpoints.OcppCommandResult.value

    reply_token = client.ocpp.send_ocpp(submit_path, ocpp_payload)
    print("Reply token:", reply_token)

    result = client.ocpp.poll_reply(
        reply_path_template,
        reply_token,
        poll_interval_s=1.0,
        timeout_s=60.0,
    )
    print("OCPP result:", result)


if __name__ == "__main__":
    main()
