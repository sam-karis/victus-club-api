# FAQ and troubleshooting

Common questions for the Victus Club API, a FastAPI learning project for managing clubs, memberships and activities in a learning institution.

## FAQ

### How do I run the API locally?

Follow the README setup, install dependencies with uv, configure the database connection, run migrations, then start the FastAPI application. Open the interactive docs at /docs to try endpoints.

### Which database does the project use?

The project is set up for PostgreSQL with SQLAlchemy and Alembic migrations. Check the local environment values before running migration commands.

### How are clubs, members and activities related?

Clubs have members and activities. Membership records link users to clubs, and activities belong to a club. Check the schemas and models before changing relationship fields.

### How do I test an endpoint quickly?

Use the /docs page for manual checks, then add or run an automated test for behaviour you change. Include the request body and response status in bug reports.

## Troubleshooting

### The application fails to start

Check the Python version, dependency install, environment values and database availability. Read the first traceback rather than only the final line.

### Database connection errors

Confirm PostgreSQL is running, the database exists, and the connection string uses the right host, port, database name and credentials. Do not commit real credentials.

### Migrations fail or tables are missing

Check the current Alembic revision, review pending migrations, and confirm the database URL used by Alembic matches the application. Avoid editing an applied migration to fix a local problem.

### Requests return validation errors

Compare the request body with the schema shown in /docs. Check required fields, data types, dates and enum values before changing server code.

### A club or membership change does not appear

Confirm the request succeeded, refresh the list endpoint, and check that you are looking at the same database used by the running server. Note the club and user identifiers in any report.

## Reporting a problem

Include the commit, Python version, command used, endpoint, request body with private data removed, expected response, actual response and relevant traceback lines.
