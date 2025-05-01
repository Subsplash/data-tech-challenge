# data-tech-challenge

This data analytics challenge provides a form of a coding assessment which allows interviewers and a candidate to be on a common footing during subsequent interviews, more effectively discuss the approaches, thought processes, and techniques demonstrated in the resulting script.

The objective of this challenge is to create a dimensional data mart. The challenge is separated into three parts.

* The Python code needed to interact with the database and layer the parts of this challenge together is provided.
* The challenge parts are structured so they build on the previous parts.

## Running The Challenge

All of the challenge parts use the same command to load data, below is an example of the command and the list of flags that control how it behaves.

```shell
# The base command will run all of the steps to load data for the challenge with minimal logging.
python -m data-challenge
```

```shell
# The step flag controls how far through the challenge it will attemp to load data.
# Valid values are `setup`, `models`, and `build-models`. `build-models` is the default value for --step
# In this example the challenge would run the setup and models steps,
python -m data-challenge --step=models
```

```shell
# The skip previous flag will block and previous steps from running and only run the one you define with --step
# This can be useful for some situations suich as this is first time you're running a new step.
python -m data-challenge --step=build-models --skip-previous
```

```shell
# The default log level is info, but it can be changed to default to show additional logs, such as query statistics
# and the full sql statements ran during steps.
--log-level=DEBUG
```

```shell
# This flag adds the filename and line number fields to log messages.
-v
```

## Part 1 - Setup

To load the sqlite db with the raw csv data into [model](src/raw.sql) run the following command:

```shell
python -m data-challenge --step=setup
```

### Part 1 - Setup Success Criteria 🏆

After successful completetion of the setup you can run the following test to ensure the database has the intended
3,521,001 rows.

```shell
pytest -k setup
```

## Part 2 - Create Dimensional Data Models

During this part, the candidate will be asked to create a `dimensional data mart` for the given data set that can be used to answer the following questions:

* <div id="q1">What is the total number of candidates?</div>
* <div id="q2">What is the total number of counties?</div>
* <div id="q3">What is the total votes by candidate?</div>
* <div id="q4">What was the total number of votes cast?</div>
* <div id="q5">What is the total number of votes by county?</div>
* <div id="q6">Who won the election?</div>

The data models should be created in [sql/models.sql](sql/models.sql) following the instructions in that file.

You can use the following commands to have your models loaded into the database:

```shell
# You can add the --skip-previous flag if you don't want the setup step to also be ran
python -m data-challenge --step=models
```

### Part 2 - Success Criteria 🏆

Upon successful completion of [Part 2](#part-2---create-dimensional-data-models), the candidate should have a file containing all data models that will be used in the subsequent parts. You can run the following test to ensure your model DDL is valid and was properly loaded:

```shell
pytest -k models
```

## Part 3 - Analyze the Data

During this part, the candidate will be asked to write SQL queries in the to answer the questions outlined in [Part 2](#part-2---create-dimensional-data-models). Use the [sql/build_models.sql](./sql/build_models.sql) file to add any queries needed to populate your models. The queries used to answer the data challenge questions should reside in their respective files.:

* [sql/build_models.sql](sql/build_models.sql) - Used to populate your models.
* [sql/total_candidates.sql](sql/total_candidates.sql) - Tests will use this query to answer the [question](#q1)
* [sql/total_counties.sql](sql/total_counties.sql) - Tests will use this query to answer the [question](#q2)
* [sql/total_votes_candidates.sql](sql/total_votes_candidates.sql) - Tests will use this query to answer the [question](#q3)
* [sql/total_votes_cast.sql](sql/total_votes_cast.sql) - Tests will use this query to answer the [question](#q4)
* [sql/total_votes_county.sql](sql/total_votes_county.sql) - Tests will use this query to answer the [question](#q5)
* [sql/total_votes.sql](sql/total_votes.sql) - Tests will use this query to answer the [question](#q6)

Each sql file contains a prompt to help the candidate begin writing their query.
To load the sqlite db have it process your models you can run the following command:

```shell
# You can add the --skip-previous flag if you don't want the setup and models steps to also be ran
python -m data-challenge --step=build-models
```

### Part 3 - Success Criteria 🏆

Upon successful completion of [Part 3](#part-3---analyze-the-data) the queries should answer the questions from [Part 2](#part-2---create-dimensional-data-models).

You can verify the results of your data by all the tests with:

```shell
pytest
```

If your having an issue with a specific test you can run restrict the tests a few different ways:

```shell
# This will only run the test to validate the winner and their vote count
pytest tests/challenge_test.py::test_winner
```

```shell
# You can also run tests base of keyword

# will run just test_winner
pytest -k winner

# this will run test_votes_by_county and test_votes_by_candidate
pytest -k by
```
