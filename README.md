# helm-contact

Flask API to send contact form emails via SendGrid.

## Environment variables

| Variable | Description |
|---|---|
| `SENDGRID_API_KEY` | SendGrid API key |

## Routes

### POST /contact/create

Send a contact email.

**Required fields:** `name`, `email`, `subject`, `content`

```bash
curl -X POST http://localhost:5004/contact/create \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com", "subject": "Hello", "content": "I would like to get in touch."}'
```

**Responses:**

```json
// 200
{"msg": "Email sent successfully"}

// 400
{"msg": "name, email, subject, and content are required"}

// 500
{"msg": "Failed to send email"}
```
