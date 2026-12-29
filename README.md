
# Multi-Tool Triage Agent

An AI-powered customer support triage system built using Python and Google's Gemini API. It automatically understands customer complaints, classifies support tickets, retrieves order information, checks refund eligibility, and escalates complicated issues to human support.

## Features

- **Ticket Classification:** Automatically classifies customer complaints into different categories.
- **Order Lookup:** Retrieves order details using an Order ID.
- **Refund Eligibility:** Checks whether an order is eligible for a refund review.
- **Human Support Escalation:** Forwards complicated customer issues to human support.
- **Gemini AI Integration:** Uses Google's Gemini API for intelligent tool calling.
- **Tool-Call Logging:** Displays tool names, arguments, and execution results.
- **Safety Limit:** Restricts the agent to a maximum of five execution cycles per request.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- Python Dotenv
- JSON

## Project Structure

Multi-Tool-Triage-Agent/
│
├── agent.py
├── tools.py
├── main.py
├── .env
├── .gitignore
└── README.md

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

   cd Multi-Tool-Triage-Agent

3. Install the required dependencies:

   pip install google-genai python-dotenv

4. Create a `.env` file and add your Gemini API key:

   GEMINI_API_KEY=your_api_key_here

5. Run the AI agent:

   python agent.py

## Example Input

My order ORD101 has not arrived. Please check the order and help me.

## Example Capabilities

- Classifies customer complaints.
- Retrieves order information.
- Checks refund eligibility.
- Escalates unresolved complaints.
- Logs every tool call.

## Safety

The agent uses a maximum five-cycle execution limit to prevent continuous tool-calling loops.

## Future Improvements

- Database integration.
- Web-based customer support dashboard.
- Customer authentication.
- Persistent ticket history.
- Advanced analytics and reporting.

## Author

Anushka Jagtap

## License

This project is developed for educational and learning purposes.
