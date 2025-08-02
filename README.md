AI Student Support Agent
This project is a command-line chatbot designed to act as an initial point of contact for students in an online course. It's built to answer common questions autonomously and escalate more complex inquiries to a human support agent. The project demonstrates a basic AI-powered workflow using a simulated LLM (Large Language Model) API.

Features
Automated Q&A: Answers questions about the course syllabus, assignments, and instructor information.

Intelligent Escalation: Identifies questions that require human intervention, such as payment or refund issues, and flags them for a human support team.

Structured Output: Processes a structured prompt and returns a JSON-formatted response for easy handling by the application.

Project Structure
The project is organized into three Python files to keep the logic separate and clean.

student_support_agent/
├── agent.py                 # Core agent logic and LLM interaction
├── config.py                # Placeholder for API keys and configuration
├── knowledge_base.py        # The simulated course information database
└── main.py                  # The main script to run the chatbot

How to Run
Follow these steps to get the student support agent running on your machine.

Create the Project Folder: Make a new folder for the project and navigate into it using your terminal.

Create the Files: Inside the folder, create the four Python files: config.py, knowledge_base.py, agent.py, and main.py. Copy the code from the project files into their respective files.

Run the Main Script: Open a terminal within the project folder in VS Code and run the following command:

python3 main.py

Usage
Once the script is running, the chatbot will greet you and prompt you for a question.

To ask a question: Type your query and press Enter.

To exit: Type exit and press Enter.

Sample Questions:
What is the course syllabus about?

When is the final assignment due?

I have a question about payment.

How do I get a refund?

Future Enhancements
Real API Integration: Replace the mock mock_openai_api_call function with an actual call to the OpenAI API using a library like openai or requests.

Database Migration: Move the COURSE_INFO from a Python dictionary to a more scalable database like Firestore or a JSON file.

User Interface: Build a web or desktop interface using a framework like Flask to provide a more user-friendly experience than the command line.