import logging

import requests

from modules.pets import Pets
from utilities.files_utility import to_csv
from utilities.logger import create_logger
from utilities import config
from utilities.webservice_handler import get_json


def main():
    try:
        # initialize logger
        create_logger()

        # retrieve json: http:GET
        resp = get_json(config.JSON_WEB_SERVICE_URL)

        # validation
        if resp.status_code != 200 or len(resp.json()) == 0:
            logging.error(resp.status_code)
            raise requests.exceptions.RequestException(resp)

        # parse json data, normalize/flatten/filter/group/sort
        pets = Pets(resp.json())
        pets.parse_json()

        # output: pets.txt
        to_csv(pets.owner_male, pets.owner_female)

    except Exception as e:
        logging.error(e)


if __name__ == '__main__':
    main()
