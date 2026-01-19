import os
from dotenv import load_dotenv

from cloud_api_examples.config import load_settings
from cloud_api_examples.client import CloudApiClient
from cloud_api_examples.api_spec import ApiEndpoints


def main():
    load_dotenv()
    client = CloudApiClient(
        load_settings(), username=os.environ["OAUTH2_USER"], password=os.environ["OAUTH2_PASS"])

    # Pure REST call example, gets Charging Station information:
    resp = client.get(ApiEndpoints.GetChargerInfo.value)
    print(resp.json())


if __name__ == "__main__":
    main()
