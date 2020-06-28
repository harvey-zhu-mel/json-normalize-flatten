from environs import Env

env = Env()
env.read_env()  # read .env file, if it exists

LOG_FILENAME = env.str('LOG_FILENAME', 'json-normalize-flatten.log')

LOG_FORMAT = env.str('LOG_FORMAT', '%(asctime)s :: %(levelname)s :: %(message)s')

LOG_LEVEL = env.str('LOG_LEVEL', 'INFO')

JSON_WEB_SERVICE_URL = env.str('JSON_WEB_SERVICE_URL')
