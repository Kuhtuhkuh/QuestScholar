QuestScholar Agent: Find the Right Opportunity for You!
You must read the following document to use QuestScholar in its intended purpose. This guide outlines how each part of QuestScholar works and provides instructions on running it optimally. Open the entire folder in a Python code editor.

Table of Contents
    • API Keys
        ◦ OpenAI
        ◦ Groq
        ◦ RapidAPI
    • Google Calendar
    • User Interface
    • How to Use

API Keys
Your API keys enable the agent to connect to other systems and databases. QuestScholar utilizes the Groq (llama-3.3-70b-versatile) LLM, the OpenAI (gpt-3.5-turbo) LLM, and the InternshipAPI from RapidAPI. To run this agent, you must have at least one LLM key. You can not run QuestScholar without it. The research_team of agents can use either Groq or OpenAI. In your code editor, make a file named “.env” 

OpenAI
Go to this website: https://platform.openai.com/settings/proj_JisM0Ha0zNU9Cm0eXqBoDPSN/api-keys 
You should either create an account or log in to OpenAI.
Click “Create new secret key.”
Name your key something descriptive, like “QuestScholar Agent.”
Copy your API Key. Save it in a local document. DO NOT LOSE IT. You won’t see it again. 
In the .env file, write OPENAI_API_KEY=“” and paste your key between the quotations. Leave no extra spaces.

Groq
Go to this website: https://console.groq.com/keys?ref=zinyando.com 
You should either create an account or log in to Groqcloud.
Click “Create API Key.”
Name your key something descriptive, like “QuestScholar Agent.”
Copy your API Key. Save it in a local document. DO NOT LOSE IT. You won’t see it again. 
In the .env file, write GROQ_API_KEY=“” and paste your key between the quotations. Leave no extra spaces.
 
RapidAPI
Go to this website: https://rapidapi.com/fantastic-jobs-fantastic-jobs-default/api/internships-api
Click “See what subscription plans this API provides.”
Choose the free plan.
Create an account or log in to Rapid.
Subscribe.
Copy the X-RapidAPI-Key
Save it in a local document. DO NOT LOSE IT. You won’t see it again. 
In the .env file, write RAPIDAPI_KEY=“” and paste your key between the quotations. Leave no extra spaces.

Google Calendar
The Google Calendar API requires OAuth authentication to run in the Agent. 
Google provides an extensive tutorial on how to do this, here
You will need to edit any files as directed in the instructions.

User Interface
QuestScholar uses the Agno Playground. To connect with the Playground, you must create an Agno account: here.
Then, run the local QuestScholar_Workflow.py file and click the link it creates in the terminal, which will take you to the Playground. 
Once you’re there, click “SELECT AN ENDPOINT” and choose the local host for your code.
You will then be able to run QuestScholar in a cleaner UI.

How to Use
Using QuestScholar is simple; it begins by asking for your name. Since this is your first time running the file, you will need to make a profile. After providing your name, return to the location where QuestScholar_Workflow.py is running locally and follow the prompts to create a profile. Then, you can go back to Playground, and QuestScholar will automatically begin to find your opportunities for you and add them to your Google Calendar.

Questions?
Contact: k.takeyacpaul@gmail.com,janessaalerre@gmail.com, briannagonza763@gmail.com
Email Template
