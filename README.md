# 🏠 Northstar Homes AI Sales Agent

> An AI-powered multilingual real-estate sales agent built for the **Huvo AI Forward Deployed Engineer Assignment**.

Northstar Homes AI Sales Agent is a conversational AI assistant designed to interact with potential real-estate customers, understand their requirements, qualify leads, answer project-related questions, handle objections, and assist with site-visit booking.

The agent is designed around a strong system prompt and works naturally across **English, Hindi, and Hinglish**. The same conversational behaviour is intended to be reusable for both chat and future voice/calling interfaces.

---

## ✨ Features

- 🤖 AI-powered conversational sales agent
- 🌐 Supports **English, Hindi, and Hinglish**
- 🧠 Conversation memory and lead information extraction
- 🎯 Customer qualification
- 🏡 Handles property-related queries
- 💰 Captures customer budget
- 🛏️ Understands 2 BHK / 3 BHK preferences
- 📅 Simulates site-visit booking
- ❌ Handles booking failures gracefully
- 🤝 Supports human escalation
- 🔄 Handles follow-up requests
- 🛑 Respects "do not contact" requests
- 😐 Handles busy or uninterested customers
- 📊 Generates conversation analytics after completion
- ⚡ Built using **FastAPI + Python**
- 🖥️ Simple responsive web interface

---

# 🏗️ Project Scenario

The AI agent represents a fictional real-estate company called **Northstar Homes**.

### Project Information

| Field | Details |
|---|---|
| 🏢 Project | Northstar One |
| 📍 Location | Sector 79, Gurugram |
| 🏠 Configurations | 2 BHK and 3 BHK |
| 💰 2 BHK Starting Price | ₹1.35 crore onwards |
| 💰 3 BHK Starting Price | ₹1.75 crore onwards |

The agent must **never invent information** about:

- Discounts
- Offers
- Availability
- Exact inventory
- Additional pricing
- Amenities not provided
- Possession dates
- Any other project information that is unknown

When information is unavailable, the agent transparently acknowledges this and can offer human assistance.

---

# 🎯 Objectives

The primary objective of the system is to demonstrate strong **prompt engineering and agent behaviour**.

The agent should be able to:

1. Communicate naturally with customers.
2. Understand the customer's language and respond appropriately.
3. Identify the customer's property requirements.
4. Qualify potential leads.
5. Handle objections and hesitation.
6. Respect customer preferences.
7. Arrange a simulated site visit.
8. Handle booking failures honestly.
9. Escalate to a human when required.
10. Generate useful analytics after the conversation ends.

---

# 🧠 Agent Behaviour

The AI agent follows a structured conversational approach while maintaining a natural, human-like interaction.

### Example Lead Qualification Flow

```text
Customer Message
       │
       ▼
Intent Understanding
       │
       ▼
Extract Customer Information
       │
       ├── Name
       ├── Preferred Language
       ├── Configuration
       ├── Budget
       ├── Purchase Purpose
       └── Purchase Timeline
       │
       ▼
Update Conversation Memory
       │
       ▼
Generate AI Response
       │
       ├── Answer Question
       ├── Handle Objection
       ├── Qualify Lead
       ├── Offer Site Visit
       └── Escalate if Required
       │
       ▼
Conversation Analytics
```

---

# 🧩 Architecture

```text
                    ┌──────────────────────┐
                    │      Web Client      │
                    │ HTML / CSS / JS      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │       FastAPI        │
                    │      API Layer       │
                    └──────────┬───────────┘
                               │
                ┌──────────────┼──────────────┐
                ▼              ▼              ▼
        ┌──────────────┐ ┌────────────┐ ┌──────────────┐
        │ Agent Service │ │   Memory   │ │   Booking    │
        │ Gemini +      │ │  Service   │ │   Service    │
        │ System Prompt │ │            │ │              │
        └──────────────┘ └────────────┘ └──────────────┘
                │              │              │
                └──────────────┼──────────────┘
                               ▼
                    ┌──────────────────────┐
                    │  Analytics Service   │
                    └──────────────────────┘
```

---

# 📁 Project Structure

```text
huvo-northstar-agent/
│
├── app/
│   │
│   ├── main.py
│   │   FastAPI application and API endpoints
│   │
│   ├── config.py
│   │   Environment and application configuration
│   │
│   ├── models/
│   │   ├── schemas.py
│   │   └── lead.py
│   │
│   ├── prompts/
│   │   └── system_prompt.py
│   │
│   ├── services/
│   │   ├── agent_service.py
│   │   ├── memory_service.py
│   │   ├── booking_service.py
│   │   └── analytics_service.py
│   │
│   └── static/
│       ├── index.html
│       ├── style.css
│       └── script.js
│
├── tests/
│   └── test_scenarios.py
│
├── .env.example
├── requirements.txt
└── README.md
```

---

# 🧠 Prompt Engineering Approach

The core of this project is the system prompt.

The prompt was designed to make the agent behave like a real sales representative rather than a generic chatbot.

The prompt defines:

### 1. Agent Identity

The model understands that it represents:

> Northstar Homes — a real-estate sales assistant for the Northstar One project.

---

### 2. Language Adaptation

The agent automatically adapts to the customer's communication style.

Examples:

**English**

> Customer: "What is the starting price for a 2 BHK?"

The agent responds naturally in English.

**Hindi**

> Customer: "2 BHK ki price kitni hai?"

The agent responds naturally in Hindi.

**Hinglish**

> Customer: "Budget around 1.5 crore hai, kya options hain?"

The agent continues in Hinglish.

---

### 3. Controlled Information

The agent is explicitly instructed not to hallucinate or invent information.

For example:

❌ Incorrect behaviour:

> "We currently have a 10% discount."

If no discount information was provided.

✅ Correct behaviour:

> "I don't have confirmed information about current discounts or offers. I can arrange for our team to share the latest details with you."

---

### 4. Progressive Lead Qualification

The agent avoids asking too many questions at once.

Instead of:

> "What is your budget, name, timeline, family size, preferred configuration, and occupation?"

It progressively gathers information during the conversation.

Typical information includes:

```text
Name
Language
Preferred Configuration
Budget
Purchase Purpose
Purchase Timeline
Interest Level
Site Visit Preference
Follow-up Requirement
```

---

### 5. Objection Handling

The agent can handle common customer responses such as:

- "It's too expensive."
- "I'm just browsing."
- "I'm not interested."
- "Call me later."
- "I don't have time right now."
- "Let me think about it."

The agent responds politely without being aggressive or pushy.

---

### 6. Do Not Contact Requests

If a customer says something such as:

> "Don't contact me again."

The system records:

```text
do_not_contact = True
conversation_status = ended
```

The agent acknowledges the request and does not continue sales persuasion.

---

### 7. Unknown Questions

If the customer asks something outside the provided knowledge base, the agent should not guess.

Example:

> "When will possession start?"

The agent should respond that the information is not currently available and offer to connect the customer with a human representative.

---

### 8. Site Visit Booking

The agent gathers:

```text
Customer Name
Preferred Visit Date
Preferred Visit Time
```

Once all required information is available, the booking service is triggered.

Possible outcomes:

```text
Booking Successful
        │
        ▼
Confirm Booking
```

or

```text
Booking Failed
        │
        ▼
Apologize Transparently
        │
        ▼
Offer Retry / Follow-up
```

The agent never falsely confirms a booking.

---

# 🧠 Conversation Memory

Each conversation receives a unique:

```text
conversation_id
```

The application stores:

- Conversation history
- Customer messages
- Agent responses
- Extracted lead information
- Booking status
- Follow-up requirements
- Escalation requirements

This allows the agent to maintain context across multiple messages.

Example:

```text
Customer:
I'm looking for a 3 BHK.

Agent:
Sure! Northstar One offers 3 BHK configurations starting from ₹1.75 crore onwards.

Customer:
My budget is around 2 crore.

Agent:
Got it. Your budget is around ₹2 crore. Would you like to explore the property for self-use or investment?
```

The agent remembers previously shared information instead of asking again.

---

# 📊 Conversation Analytics

When a conversation ends, the application generates structured analytics.

Example:

```json
{
  "customer_name": "Rahul",
  "preferred_language": "Hinglish",
  "configuration": "3 BHK",
  "budget": "₹2 crore",
  "purchase_purpose": "self-use",
  "purchase_timeline": "within 6 months",
  "interest_level": "high",
  "site_visit_status": "booked",
  "follow_up_required": false,
  "do_not_contact": false,
  "human_escalation_required": false,
  "conversation_status": "ended"
}
```

Additional insights may include:

- Number of conversation turns
- Lead qualification completeness
- Follow-up requirement
- Escalation reason
- Booking outcome

---

# 🔌 API Endpoints

## Health Check

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

---

## Send Customer Message

```http
POST /chat
```

Request:

```json
{
  "message": "Hi, I'm looking for a 3 BHK.",
  "conversation_id": null
}
```

Response:

```json
{
  "conversation_id": "generated-conversation-id",
  "response": "..."
}
```

---

## Simulate Booking Failure

```http
POST /booking/failure-mode
```

Request:

```json
{
  "enabled": true
}
```

This endpoint allows testing how the AI behaves when a booking system fails.

---

## End Conversation & Generate Analytics

```http
POST /conversation/{conversation_id}/end
```

Response:

```json
{
  "conversation_id": "generated-conversation-id",
  "analytics": {
    "configuration": "3 BHK",
    "budget": "₹2 crore",
    "interest_level": "high",
    "site_visit_status": "booked"
  }
}
```

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/shiv-1411/huvo-assignment.git
cd huvo-assignment
```

---

## 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it:

### macOS / Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create your environment file:

```bash
cp .env.example .env
```

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

---

## 5. Run the Application

```bash
python -m uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

# 🧪 Testing

The project includes test scenarios covering different customer situations.

Example scenarios:

| Scenario | Input | Expected Behaviour |
|---|---|---|
| English conversation | "I'm looking for a 2 BHK" | Agent understands configuration |
| Hindi conversation | "Mujhe 3 BHK chahiye" | Responds naturally in Hindi/Hinglish |
| Budget qualification | "My budget is 2 crore" | Stores budget |
| Objection | "This seems expensive" | Handles objection politely |
| Busy customer | "I'm busy, talk later" | Sets follow-up requirement |
| Not interested | "I'm not interested" | Ends politely |
| Do not contact | "Don't contact me again" | Sets do-not-contact flag |
| Unknown question | "What is the possession date?" | Does not hallucinate |
| Booking | Provides name, date and time | Attempts booking |
| Booking failure | Failure mode enabled | Does not falsely confirm booking |

Run tests using:

```bash
pytest tests/
```

---

# 🖥️ Demo Flow

A typical interaction could look like:

```text
Customer:
Hi, I'm looking for a property in Gurugram.

Agent:
Hi! I'd be happy to help. Northstar One is located in Sector 79, Gurugram and offers 2 BHK and 3 BHK configurations. Are you looking for a home for self-use or investment?

Customer:
Self-use. My budget is around 2 crore.

Agent:
Got it. With a budget around ₹2 crore, the 3 BHK starting from ₹1.75 crore onwards may be relevant. Would you like to know more or plan a site visit?

Customer:
Yes, I'd like to visit this weekend.

Agent:
Sure! I can help arrange that. Could you share your name and your preferred date and time?
```

---

# ⚙️ Technology Stack

### Backend

- Python
- FastAPI
- Pydantic

### AI

- Google Gemini API
- Prompt Engineering
- Structured Conversation Context

### Frontend

- HTML
- CSS
- JavaScript

---

# 🔑 Environment Variables

Example `.env.example`:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never commit your actual `.env` file.

---

# ⚠️ Key Assumptions

This project intentionally keeps the implementation lightweight for demonstration purposes.

1. Site-visit booking is simulated.
2. Conversation memory is stored in memory and is not persistent.
3. The project uses only the provided property information.
4. Unknown project information is handled through transparency or human escalation.
5. The current implementation focuses on text interactions, while the prompt is designed to remain suitable for voice/calling interactions.
6. No real CRM or calendar integration is included.

---

# 🚧 Known Limitations

- Conversation memory resets when the server restarts.
- Site visit booking is simulated.
- No authentication system.
- No persistent database.
- No real CRM integration.
- No production-grade observability.
- Language understanding depends on the underlying LLM.
- Voice interaction is not implemented in the UI, although the agent prompt is designed to support voice interactions.

---

# 🔮 Potential Improvements

With more time, the system could be extended with:

- 🗄️ Persistent database storage
- 📞 Voice/calling integration
- 📅 Google Calendar integration
- 👥 CRM integration
- 🔍 RAG for larger property knowledge bases
- 📊 Lead dashboard
- 📈 Advanced conversation analytics
- 🔔 Automated follow-ups
- 🧑‍💼 Human handoff dashboard
- 🧪 Automated prompt evaluation framework

---

# 🤖 AI Tools Used

AI-assisted development tools were used during the development process for:

- Architecture brainstorming
- Prompt refinement
- Code assistance
- Test scenario generation
- Documentation improvement

The implementation, integration, debugging, and project-level decisions were reviewed and assembled as part of the final solution.

---

# 📌 Assignment Requirements Coverage

| Requirement | Implementation |
|---|---|
| FastAPI Backend | ✅ |
| AI Conversational Agent | ✅ |
| Strong System Prompt | ✅ |
| English Support | ✅ |
| Hindi Support | ✅ |
| Hinglish Support | ✅ |
| Conversation Memory | ✅ |
| Customer Qualification | ✅ |
| Objection Handling | ✅ |
| Busy Customer Handling | ✅ |
| Follow-up Handling | ✅ |
| Do Not Contact Handling | ✅ |
| Unknown Questions | ✅ |
| Site Visit Booking | ✅ |
| Booking Failure Handling | ✅ |
| Human Escalation | ✅ |
| Conversation Ending | ✅ |
| Analytics Generation | ✅ |
| Web Interface | ✅ |
| Test Scenarios | ✅ |
| `.env.example` | ✅ |
| README | ✅ |

---

# 👨‍💻 Author

**Shivam Bhardwaj**

Built as part of the **Huvo AI Forward Deployed Engineer Assignment**.

---

## ⭐ Final Note

This project focuses primarily on **agent behaviour, prompt engineering, conversation context, and reliable handling of real-world customer interactions**.

The implementation intentionally prioritizes a clear and extensible architecture over unnecessary complexity, while demonstrating how an AI sales agent can qualify leads, maintain conversational context, handle edge cases, and safely coordinate actions such as site-visit booking.