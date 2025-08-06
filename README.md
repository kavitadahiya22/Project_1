# Penetration Testing Automation with Crew AI

This project implements an automated penetration testing system using FastAPI, Crew AI, Ollama, and MongoDB.

## Prerequisites

- Python 3.8+
- MongoDB
- Ollama (with deepseek model)

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install and start MongoDB
4. Install and start Ollama
5. Create a .env file with the following variables:
   ```
   MONGODB_URI=mongodb://localhost:27017
   DB_NAME=pentest_reports
   OLLAMA_BASE_URL=http://localhost:11434
   ```

## Running the Application

Start the FastAPI server:
```bash
uvicorn main:app --reload
```

## API Endpoints

- POST /invoke-pentest
  - Initiates a penetration test
  - Required parameter: target_url (string)

- GET /download-report/{report_id}
  - Downloads the PDF report for a specific test

## Features

- Automated penetration testing using Crew AI agents
- MongoDB integration for storing test results
- PDF report generation
- RESTful API interface




## example website

https://raxis.com/pentest-consult/
