# Text Moderation & Classification API

This project simulates an OpenAI-like text moderation and classification API using open source models from Hugging Face.

### Why this project?

OpenAI charges for moderation and classification services. This API combines both tasks (moderation + zero-shot classification) in one request, making it ideal for local testing or integration with workflow tools like n8n without extra API costs.



### Installation

1. Create and activate a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

### Run locally

```bash
python app.py
```

The API will be available at http://localhost:5000/classify accepting POST requests with JSON body:

```bash
{
  "text": "Your text to moderate and classify"
}
```
The response contains both the moderation label and the predicted category.

### Example use case
You can use this API in tools like n8n to simulate OpenAI's moderation + classification in a single step, avoiding API usage fees while keeping a similar workflow.