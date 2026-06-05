# Startup Idea Validator 

An AI-powered web app that turns a rough startup idea into a structured, investor-style breakdown in seconds. Describe your idea, and a large language model returns a clear go/no-go analysis covering problem validation, market fit, competitors, and key risks. Analyses can be saved and revisited from a public history page.

Built with Python, Django, and NVIDIA's LLM API.



## Screenshots

**Landing page**

![Landing page](screenshots/landing.png)

**AI analysis results**

![AI analysis results](screenshots/results.png)

## Overview

Submit four quick details about your idea — name, description, target market, and the problem it solves — and the app sends them to an LLM, which returns a five-part analysis rendered as clean cards:

1. **Problem Validation** — is this a real problem worth solving?
2. **Market Assessment** — who's the audience and how big is it?
3. **Potential Competitors** — who else is in this space?
4. **Key Risks** — what could sink it?
5. **Go / No-Go Recommendation** — a clear verdict

### Features

* **AI-generated analysis** powered by NVIDIA's LLM API (Llama 3.1)
* **Save & revisit** — analyses are stored in a database and browsable from a history page, newest first, with a detail view for each
* **Smart input validation** — length checks plus gibberish detection so the model only sees real ideas
* **Graceful failure** — if the AI service is unavailable, the user sees a friendly message instead of a crash
* **Responsive UI** — modal-based form, card layout, and automatic light/dark mode

## Instructions for Build and Use

Steps to build and run the software:

1. Clone the repository
   ```bash
   git clone https://github.com/moffatluke/startup-idea-validator.git
   cd startup-idea-validator
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # macOS / Linux
   ```
3. Install the dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Add your API key — create a `.env` file in the project root:
   ```
   NVIDIA_API_KEY=your_key_here
   ```
5. Set up the database and start the server
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

Instructions for using the software:

1. Open **http://127.0.0.1:8000/** in your browser
2. Click **Validate My Idea** and fill out the four fields
3. Click **Analyze** to get your AI breakdown
4. Click **Save Analysis** to store it, then visit **Past Analyses** to revisit any saved idea

## Development Environment

To recreate the development environment, you need the following software and libraries:

* Python 3.13+
* Django 6.0.5
* `openai` 2.x (used as the OpenAI-compatible client for the NVIDIA API)
* `python-dotenv` (loads the API key from `.env`)
* SQLite (bundled with Python — no separate install)
* A free [NVIDIA API key](https://build.nvidia.com/models)
* Editor: Visual Studio Code

## Useful Websites to Learn More

I found these websites useful in developing this software:

* [Django Documentation](https://docs.djangoproject.com/en/stable/)
* [Django Models & the ORM](https://docs.djangoproject.com/en/stable/topics/db/models/)
* [Django Forms & Validation](https://docs.djangoproject.com/en/stable/topics/forms/)
* [NVIDIA Build (model catalog & API)](https://build.nvidia.com/models)
* [OpenAI Python SDK](https://github.com/openai/openai-python)
* [MDN Web Docs — CSS](https://developer.mozilla.org/en-US/docs/Web/CSS)

## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] User accounts so each person sees only their own saved analyses
* [ ] Edit and delete saved analyses from the history page
* [ ] Pagination / search on the history page as the list grows
* [ ] Export an analysis to PDF
* [ ] Deploy the app to a public host 
