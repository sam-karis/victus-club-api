# Release checklist

Use this checklist before deploying a Victus Club API release.

## Before tagging

- [ ] Confirm the version in `pyproject.toml` matches the intended release.
- [ ] Install dependencies from `uv.lock` in a clean environment.
- [ ] Run the test suite and fix any failures.
- [ ] Review Alembic migrations for upgrade and downgrade safety.
- [ ] Start the FastAPI app locally and check the OpenAPI docs load.
- [ ] Smoke test club, member and event endpoints with sample data.

## After deploying

- [ ] Confirm the health endpoint and API docs respond in production.
- [ ] Check application logs for migration or startup errors.
- [ ] Publish release notes covering API changes and required environment updates.
