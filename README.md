# JSON normalize and flatten
Normalize the nested Json data into a flat dataframe, apply the filter/group/sort operations to the dataframe and output the final results to a text file.

# Install Requirements
- Python 3.7+
- git
- pip

# Development Setup

create virtual environment and install the dependencies
```bash
python3 -m venv venv   # the second venv is virtualenv name
source venv/bin/activate
pip install -r requirements.txt
```
Customize the local settings in .env

# Run
```bash
python app.py
```

# Testing
```bash
python -m unittest tests/test_pets_json.py
```

# Deployment Configuration
Mandatory env vars:
- JSON_WEB_SERVICE_URL

Optional env vars:
- LOG_FILENAME
- LOG_FORMAT 
- LOG_LEVEL 

# Introduction / High Level Plan
Retrieve the JSON data from a json web service, and then consume the json data and output a list of all cats in alphabetical order under a heading of gender of their owner.

# Design Details per AC
1. Retrive the json data from a json web service
2. Comsume the json data
3. Filter all data by the pet type
4. Group the data by gender of pet's owner
5. Sort the output list by the pet's name in alphabetical order
6. Output the results
