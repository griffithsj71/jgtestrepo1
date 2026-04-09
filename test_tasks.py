"""
MOJ Data Engineering Technical Test
-----------------------------------

In this test you will need to ingest and process data from two different sources.

You may approach the tasks and structure your code as you see fit.

The environment already has the following packages installed and available for use:
- pandas
- requests
- pytest
- unittest

You can complete the full test with the above packages, plus standard library packages.
However, please feel free to use any additional open source packages you feel are appropriate.

You should consider that this code will be maintained and used by other engineers,
stored on GitHub and deployed into a production environment in the cloud.
"""

# Task 1: Setup
# -------------
# A) Create a new branch from main called 'tech-test-{yourname}'


# Task 2: Load the CSV data
# ------------------------------------
# A CSV file containing objects of search and their codes
# has been provided in 'data/object_of_search_codes.csv':
#
# A) Load this data into an appropriate data structure for processing.


# Task 3: Load API data
# --------------------------------
# Police data for stop and searches is available from: https://data.police.uk/docs/.
# The data required is:
#       - 'Stop and searches with no location'
#       - in the month of '2025-01'
#       - for the 'Leicestershire' police force
#
# If you are unable to access the API, the full output has been provided in
# 'data/police_data_api_stops_202501.json' - You may use this file instead.
#
# A) Ingest the required dataset from the correct API endpoint.


# Task 4: Join and enrich the data
# --------------------------------
# A) Join the API response and the CSV file data together using the 'object_of_search' column
#
# B) Create a new field in the API response data called 'arrest_flag' which equals 1 when 'outcome'
# == 'Arrest', and 0 otherwise.
# 
# C) Output the dataset as a CSV to 'output/combined_search_data.csv'


# Task 5: Unit Testing
# ---------------
# A colleague has written a function to find records
# where the suspect's age falls within a given range.
#
# A) Call the function using the sample_data given and print the output
#
# B) Explain to the panel (no need to write code):
#       - What the function does
#       - The benefits of unit testing this function
#       - What unit tests you would implement
#       - What you would add to this function if you used it in production?


def find_records_in_age_range(
    arrest_data,
    min_age,
    max_age):

    if min_age > max_age:
        raise ValueError("min_age cannot be greater than max_age.")

    matching_records = []

    for record in arrest_data:
        age = int(record["age"])

        if min_age <= age <= max_age:
            matching_records.append(record)

    return matching_records


sample_data = [
    {"age": "18", "outcome": "Arrest"},
    {"age": "25", "outcome": "Arrest"},
    {"age": "30", "outcome": "A no further action disposal"},
    {"age": "40", "outcome": "Arrest"},
]


# Task 6: Close
# -------------
# A) Commit your code to the branch 'tech-test-{yourname}'
# B) Push the branch to GitHub
