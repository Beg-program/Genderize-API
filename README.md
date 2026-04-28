# Gender Classification API

A FastAPI-based API that integrates with the Genderize API to predict gender from a given name and return a processed response.

## Features

- Accepts a `name` query parameter
- Calls the external Genderize API
- Returns:
  - predicted gender
  - probability score
  - sample size
  - confidence status
  - timestamp of processing
- Handles errors gracefully

---

## Endpoint

### Classify Name

GET `/api/classify?name={name}`

Example:

/api/classify?name=john

---

## Example Success Response

```json
{
  "status": "success",
  "data": {
    "name": "john",
    "gender": "male",
    "probability": 0.99,
    "sample_size": 1234,
    "is_confident": true,
    "processed_at": "2026-04-28T10:00:00+00:00"
  }
}
