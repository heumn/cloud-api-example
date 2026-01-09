from dotenv import load_dotenv

from cloud_api_examples.config import load_settings
from cloud_api_examples.client import CloudApiClient


def main():
    load_dotenv()
    client = CloudApiClient(load_settings())

    # Pure REST call example:
    data = client.get(f"/charging-stations/{client.charger_id}")
    print(data)


if __name__ == "__main__":
    main()
