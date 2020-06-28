import logging

import pandas as pd
from pandas import json_normalize


class Pets:
    def __init__(self, json_data):
        self.json_data = json_data
        self.owner_male = None
        self.owner_female = None

    def parse_json(self):
        logging.info(self.json_data)

        # normalize and flatten json to a dataframe
        pets = json_normalize(self.json_data, record_path='pets', meta=['name', 'gender', 'age'], record_prefix='pet.')

        # prepare the dataframe for output
        pets_group = pets[(pets['pet.type'] == 'Cat')] \
            .sort_values(['gender', 'pet.name']) \
            .groupby('gender')['pet.name'] \
            .apply(list)
        logging.info('Male > {}'.format(pets_group['Male']))
        logging.info('Female > {}'.format(pets_group['Female']))

        # output dataframe
        self.owner_male = pd.DataFrame(pets_group['Male'], columns=['Male'])
        self.owner_female = pd.DataFrame(pets_group['Female'], columns=['Female'])
