from dotenv import load_dotenv

from cloud_api_examples.config import load_settings
from cloud_api_examples.client import CloudApiClient


def main():
    load_dotenv()
    client = CloudApiClient(load_settings())

    # OCPP Call
    submit_path = f"/charging-stations/{client.charger_id}/get-full-configuration"
    reply_path_template = "/ocpp-command-results/{token}"

    ocpp_payload = {"configurationType":"FULL_INVENTORY"}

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

