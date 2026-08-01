
## POST /pet/{petId}/uploadImage
uploads an image

# Test Cases: POST /pet/{petId}/uploadImage

---

**1. Successfully upload a valid image file**
- **Steps:** Send a POST request to `/pet/123/uploadImage` with a valid JPEG file attached as multipart/form-data, using an existing `petId`
- **Expected Result:** HTTP 200 OK; response body contains a success message and metadata about the uploaded file (e.g., file name, size)

---

**2. Upload with a non-existent petId**
- **Steps:** Send a POST request to `/pet/99999/uploadImage` with a valid image file, where `petId` 99999 does not exist in the system
- **Expected Result:** HTTP 404 Not Found; response body contains an error message indicating the pet was not found

---

**3. Upload a file with an invalid file type (edge case)**
- **Steps:** Send a POST request to `/pet/123/uploadImage` with a `.txt` or `.exe` file attached instead of an image file
- **Expected Result:** HTTP 415 Unsupported Media Type (or 400 Bad Request); response body contains an error message indicating only valid image formats (e.g., JPEG, PNG) are accepted

---

## POST /pet
Add a new pet to the store

Here are 3 concise test cases for the **POST /pet** endpoint:

---

**1. Successfully add a valid pet**
- **Steps:** Send POST /pet with a valid JSON body `{"name": "Buddy", "status": "available", "photoUrls": ["http://example.com/buddy.jpg"]}`
- **Expected Result:** HTTP 200/201 returned with response body containing the created pet object and a generated `id`

---

**2. Add pet with missing required fields**
- **Steps:** Send POST /pet with an incomplete JSON body `{"status": "available"}` omitting required fields (e.g., `name`, `photoUrls`)
- **Expected Result:** HTTP 400 returned with an error message indicating which required fields are missing

---

**3. *(Edge Case)* Add pet with an extremely long name string**
- **Steps:** Send POST /pet with a `name` value containing 10,000 characters (e.g., `"name": "A" * 10000`) and otherwise valid fields
- **Expected Result:** HTTP 400 or 422 returned with a validation error indicating the name exceeds the allowed length limit, **or** if no limit is enforced, HTTP 200/201 is returned and the full name is stored without data truncation or server error

---

> **Note:** Expected status codes may vary depending on the API spec (Swagger Petstore uses 405 for invalid input). Adjust based on your implementation's documented contract.

---

## PUT /pet
Update an existing pet

Here are 3 concise test cases for the `PUT /pet` endpoint:

---

**1. Successfully Update an Existing Pet**
- **Steps:** Send a PUT request to `/pet` with a valid payload containing an existing pet ID and updated fields (e.g., `name: "Max"`, `status: "sold"`)
- **Expected Result:** HTTP `200 OK`; response body reflects the updated pet data

---

**2. Update a Pet with a Non-Existent ID**
- **Steps:** Send a PUT request to `/pet` with a valid payload structure but an ID that does not exist in the system (e.g., `id: 999999999`)
- **Expected Result:** HTTP `404 Not Found`; response body contains an appropriate error message (e.g., `"Pet not found"`)

---

**3. ⚠️ Edge Case — Update a Pet with Missing Required Fields**
- **Steps:** Send a PUT request to `/pet` with a payload that omits required fields (e.g., missing `name` or `id`)
- **Expected Result:** HTTP `400 Bad Request`; response body contains a validation error message indicating which fields are missing or invalid

---

> **Note:** Adjust field names and error messages to match your API's actual schema and contract (e.g., Swagger/OpenAPI spec).

---
