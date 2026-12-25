# Re-Mind — AI Study Companion

Week 1 assignment for the Re-Mind project under Winter in Data Science (WiDS) 6.0, Analytics Club, IIT Bombay.

A Streamlit-based chatbot powered by Google's Gemini API that stores conversations locally using JSON.

## Features

- Gemini-powered question answering
- Persistent conversation history
- Automatic timestamps in IST
- Sidebar displaying the 10 most recent questions
- Daily question counter
- Clear history functionality
- API error handling

## Tech Stack

- Python
- Streamlit
- Google GenAI SDK
- JSON
- Python-dotenv

## Installation

Clone the repository.

```bash
git clone https://github.com/Thotakuriramcharan/remind_week-1_assignment.git
cd remind_week-1_assignment
```

Create and activate a virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

## Configuration

Obtain a Gemini API key from Google AI Studio.

https://aistudio.google.com/apikey

Create a local environment file.

```bash
cp .env.example .env
```

Add your API key to the `.env` file.

## Running the Application

```bash
streamlit run app.py
```

## Data Storage

Each successful interaction is stored in chat_history.json with three fields.

- query
- response
- time

The history file is generated automatically and excluded from version control.

## Author

Thotakuri Ram Charan  
IIT Bombay
