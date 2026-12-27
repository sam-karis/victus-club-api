# Local development checklist

This repository is a learning project that uses FastAPI for a learning institution to manage clubs, membership, and activities. Use this checklist for a first local run.

## Set up

1. Create and activate a Python virtual environment.
2. Install the dependencies listed in the README or requirements file.
3. Copy any example environment file to your local environment file and fill in local values. Never commit real secrets or student data.

## Run and check

- Start the API with the command in the README and open the interactive docs page it links to.
- Create a test club, add a test member, and record a test activity, using made-up names only.
- Try one invalid request, such as a missing required field, and confirm the API returns a clear validation error.

## Before you open a pull request

- Run the test suite if the repository has one, and note any failures that already existed.
- Remove local database files, caches, and environment files from your commit.
- Describe the endpoint or behaviour you changed and how you tested it.

## Reporting an issue

Include your Python version, the exact command, the endpoint involved, and a small request example with made-up data.
