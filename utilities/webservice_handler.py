import requests
import logging

def get_json(url):
    headers = {'Content-Type': 'application/json'}
    response = requests.get(url, headers=headers)
    logging.info('HTTP:GET {}'.format(response))
    return response
