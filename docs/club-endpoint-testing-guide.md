# Club endpoint testing guide

This FastAPI project manages clubs, membership, and club activities for a learning institution. Use this guide when adding or changing an endpoint.

## Test the happy path

- Create a club with valid data and confirm the response contains the saved fields.
- Fetch the club by its identifier and list clubs to confirm it appears once.
- Add a member, then check the membership list for that club.
- Add an activity and confirm it is linked to the correct club.
- Update and delete records where the API supports it, then fetch again to confirm the change.

## Test invalid input

- Send missing required fields and expect a validation error.
- Use an identifier that does not exist and expect a clear not found response.
- Try duplicate membership or duplicate club data where uniqueness is expected.
- Send malformed dates or numbers and confirm the API rejects them without saving partial data.

## Keep tests independent

Use fresh test data for each case, avoid depending on test order, and clean up records created during manual testing. When reporting a bug, include the request, the response status, and the response body with private data removed.
