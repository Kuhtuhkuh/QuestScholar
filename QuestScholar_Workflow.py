from agno.agent import Agent
from agno.team import Team
from agno.workflow.v2.step import Step, StepInput, StepOutput
from agno.workflow.v2.workflow import Workflow
from agno.playground import Playground
from agno.models.groq import Groq
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv
import os
from agno.storage.workflow.sqlite import SqliteWorkflowStorage
from rich.prompt import Prompt

#Tools
from agno.tools.reasoning import ReasoningTools
from agno.tools.thinking import ThinkingTools
from InternshipAPITool import InternshipAPITool
from ScholarshipsWebTool import ScholarshipsWebTool
from CompetitionsWebTool import CompetitionsWebTool
from agno.tools.duckduckgo import DuckDuckGoTools
from datetime import datetime
from profile_manager import ProfileManager
import json
from calendar_tool import CalendarTool

calendar = CalendarTool()
today = datetime.now()
today_string = today.strftime("%Y-%m-%d")
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")


# Define agents for different tasks
internship_researcher = Agent(
    name="internship-agent",
    model=OpenAIChat(id="gpt-3.5-turbo"),
    tools=[
        ReasoningTools(),
        ThinkingTools(),
        InternshipAPITool(),
    ],
    instructions=["Find accurate and recent internships based on what the user is interested in by using the InternshipAPITool. If an internship has an available application deadline, include that in your response. Always include opportunity name, deadline, location, business that's hiring, and why it's a match. When calling ThinkingTools, confidence must be a float (e.g., 0.9), not a string. Never give fake information.",
                  """Your response is only a returned JSON object formatted like this:
                  {
                    \"opportunities\": [
                      {\"name\": \"Google Summer Internship\", \"deadline\": \"2025-09-01\"},
                      {\"name\": \"MIT Bio Fellowship\", \"deadline\": \"2025-08-20\"}
                    ]
                  }""",
                  ],
    show_tool_calls=False,
    markdown=False
)

scholarship_researcher = Agent(
    name="scholarship-agent",
    model=OpenAIChat(id="gpt-3.5-turbo"),
    tools=[
        ReasoningTools(),
        ThinkingTools(),
        ScholarshipsWebTool(),
    ],
    instructions=[f"The date is {today_string}. Find accurate and recent scholarships based on what the user is interested in by using the ScholarshipsWebTool. If a scholarship has an available application deadline, include that in your response. Always include opportunity name, deadline, location, business that's sponsoring, and why it's a match. When calling ThinkingTools, confidence must be a float (e.g., 0.9), not a string.",
                  """Your response is only a returned JSON object formatted like this:
                  {
                    \"opportunities\": [
                      {\"name\": \"Google Summer Internship\", \"deadline\": \"2025-09-01\"},
                      {\"name\": \"MIT Bio Fellowship\", \"deadline\": \"2025-08-20\"}
                    ]
                  }""",
                  ],
    show_tool_calls=False,
    markdown=False
)

competition_researcher = Agent(
    name="competition-agent",
    model=OpenAIChat(id="gpt-3.5-turbo"),
    tools=[
        ReasoningTools(),
        ThinkingTools(),
        CompetitionsWebTool(),
    ],
    instructions=[f"The date is {today_string}. Find accurate and recent competitions based on what the user is interested in by using the CompetitionsWebTool. If a competition has an available application deadline, include that in your response. Always include opportunity name, deadline, location, business that's hosting, and why it's a match. When calling ThinkingTools, confidence must be a float (e.g., 0.9), not a string.",
                  """Your response is only a returned JSON object formatted like this:
                  {
                    \"opportunities\": [
                      {\"name\": \"Google Summer Internship\", \"deadline\": \"2025-09-01\"},
                      {\"name\": \"MIT Bio Fellowship\", \"deadline\": \"2025-08-20\"}
                    ]
                  }""",
                  ],
    show_tool_calls=False,
    markdown=False
)

verification_agent = Agent(
name="verification-agent",
    model=OpenAIChat(id="gpt-3.5-turbo"),
    #model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        ReasoningTools(),
        ThinkingTools(),
        DuckDuckGoTools()
    ],
    instructions=[f"The date is {today_string}.",
                 "Check if the deadlines for opportunities match popular search results by searching for its application deadline. If they do not, replace the deadline with the most accurate searched deadline or 'None'. ",
                 f"Remove opportunities with deadlines before {today_string}.",
                  "Use DuckDuckGoTools to search each opportunity by searching if the opportunity is still active, and reason the results.",
                  "When calling DuckDuckGoTools, do not include square brackets after the function name. Use <function=duckduckgo_search>{...}</function> format only.",
                  "If an opportunity can not be verified to exist, do not include it in your response.",
                  "Your response should be in the same format as your query.",
                  "When calling ThinkingTools, confidence must be a float (e.g., 0.9), not a string.",
                  "Always search using the full opportunity name, not generic phrases like 'opportunity'.",
                  "You only have DuckDuckGoTools, ReasoningTools, and ThinkingTools. No other tools are at your disposal",
                  """Your final response must be a valid JSON object formatted like this:,
                    {
                      "opportunities": [
                        {"name": "Google Summer Internship", "deadline": "2025-09-01"},
                        {"name": "MIT Bio Fellowship", "deadline": "2025-08-20"}
                      ]
                    }
                    """,
                  "Do not include commentary, markdown, or tool call traces in your final output—only",
                  ],
    show_tool_calls=False,
)

#Define team that chooses which search to use based on the query
research_team = Team(
    name="Research Team",
    mode="route",
    members=[internship_researcher, scholarship_researcher, competition_researcher],
    instructions=[f"The date is {today_string}.",
                  "You are a router that directs queries to the appropriate research agent and returns a JSON file.",
                  "If the user wants internships, the query should go to the internship-agent.",
                  "If the user wants scholarships, the query should go to the scholarship-agent.",
                  "If the user wants competitions, the query should go to the competition-agent.",
                  #"After internship-agent, scholarship-agent, or competition-agent return a response to you, send the response to verification-agent.",
                  "When calling a function, make sure that the JSON files are valid and do not contain stray punctuation surch as parentheses.",
                  "Above all else, you must ALWAYS provide the most accurate information possible. Accuracy is more important than results.",
                  "When calling ThinkingTools, confidence must be a float (e.g., 0.9), not a string.",
                  """Your response is only a returned JSON object formatted like this:
                    {
                      \"opportunities\": [
                        {\"name\": \"Google Summer Internship\", \"deadline\": \"2025-09-01\"},
                        {\"name\": \"MIT Bio Fellowship\", \"deadline\": \"2025-08-20\"}
                      ]
                    }""",
                  "Do not include commentary, markdown, or tool call traces in your final output.",
                  ],
    model=Groq(id="llama-3.3-70b-versatile"),
    markdown=False,
    show_members_responses=False,
)
"""
# reliability
from typing import Optional, List, Any
from agno.agent import Agent
from agno.eval.reliability import ReliabilityEval, ReliabilityResult
from agno.models.openai import OpenAIChat
from ScholarshipsWebTool import ScholarshipsWebTool
from agno.run.response import RunResponse
from dotenv import load_dotenv, find_dotenv
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv(find_dotenv())
results: List[Any] = []

def evaluate_agent_reliability(question: str) -> Optional[ReliabilityResult]:
    agent = Agent(
        model=OpenAIChat(id="gpt-3.5-turbo"),
        instructions="You are an assistant with access to ScholarshipsWebTool to find scholarships. Use tools properly.",
        tools=[ScholarshipsWebTool()],
        retries=3
    )

    try:
        response: RunResponse = agent.run(message=question)

        # Check if tool was called; if not, skip evaluation
        if not response.tool_calls or len(response.tool_calls) == 0:
            logger.warning(f"No tool calls for prompt: '{question}'. Skipping reliability evaluation.")
            return None

        evaluation = ReliabilityEval(agent_response=response)
        result: Optional[ReliabilityResult] = evaluation.run()

        if result:
            logger.info(f"Reliability evaluation passed for prompt: '{question}'")
            results.append({
                "prompt": question,
                "eval_status": result.eval_status,
                "passed_tool_calls": result.passed_tool_calls,
                "failed_tool_calls": result.failed_tool_calls,
            })
        else:
            logger.warning(f"ReliabilityEval returned no result for prompt: '{question}'")

        return result

    except Exception as e:
        logger.error(f"Error during reliability evaluation for prompt: '{question}': {e}")
        return None

def run_reliability_test():
    test_prompts = [
        "Find scholarships for first-generation college students.",
        "List scholarships available to Hispanic high school seniors.",
        "Are there scholarships specifically for low-income students?",
        "Can you give me scholarships for students interested in STEM?",
         "Are there any scholarships for students studying design or art?",
        "I’m looking for merit-based scholarships for high school seniors."
    ]


    for prompt in test_prompts:
        print(f"\nRunning reliability evaluation for prompt:\n{prompt}")
        result = evaluate_agent_reliability(prompt)

        if result is None:
            print("⚠️ Evaluation skipped or failed due to missing tool calls or errors.")
        elif result.eval_status != "pass":
            print(f"⚠️ Evaluation did not pass. Status: {result.eval_status}")
        else:
            print("✅ Evaluation passed successfully.")
"""
#functions
def check_profile(step_input):
    manager = ProfileManager()
    name = step_input.message.strip()
    result = manager.login_or_create(name)
    if result["status"] == "logged_in":
        profile = result["profile"]
    else:
        grade = Prompt.ask("What grade are you in?")
        location = Prompt.ask("What is your location?")
        interests = Prompt.ask("What are your interests?")
        goal = Prompt.ask("What is your goal? Scholarships, internships, or competitions?")
        manager.create_profile(name, grade, location, interests, goal)
        profile = (name, grade, location, interests, goal, "")

        # Return profile as JSON string
    profile_data = {
        "name": profile[0],
        "grade": profile[1],
        "location": profile[2],
        "interests": profile[3],
        "goal": profile[4],
        "past_queries": profile[5]
    }
    return StepOutput(content=json.dumps(profile_data))

def generate_query(step_input: StepInput) -> StepOutput:
    profile_data = json.loads(step_input.previous_step_content.strip())
    query = f"{profile_data['interests']} {profile_data['goal']}"
    manager = ProfileManager()
    manager.update_queries(profile_data["name"], query)
    return StepOutput(content=query)

def verify_opps(step_input: StepInput) -> StepOutput:
    print("Raw agent output:", step_input.previous_step_content)
    ver_opps = ""

    try:
        data = json.loads(step_input.previous_step_content.strip())
        opps = data.get("opportunities", [])
    except json.JSONDecodeError:
        return StepOutput(content="Error: Could not parse opportunities list.")

    for opp in opps:
        name = opp.get("name")
        deadline = opp.get("deadline")
        if name:
            query = f"{name} deadline {deadline}" if deadline else name
            v_opp = verification_agent.run(query)
            if v_opp:
                ver_opps += f"{v_opp}\n"

    return StepOutput(content=ver_opps)

def add_opportunity_to_calendar(opp_text):
    lines = opp_text.splitlines()
    name_line = next((line for line in lines if line.startswith("Opportunity: ")), None)
    deadline_line = next((line for line in lines if line.startswith("Deadline: ")), None)

    if not name_line or not deadline_line:
        print("Opportunity missing name or deadline, skipping calendar add.")
        return

    opp_name = name_line.replace("Opportunity: ", "").strip()
    deadline_str = deadline_line.replace("Deadline: ", "").strip()
    try:
        parsed_date = datetime.strptime(deadline_str, "%Y-%m-%d")
        formatted_deadline = parsed_date.strftime("%B %d, %Y")
    except ValueError:
        print(f"Failed to parse deadline '{deadline_str}'. Expected format: 'YYYY-MM-DD'")
        return

    response = calendar.add_deadline(
        title=opp_name,
        deadline_str=formatted_deadline,
        description=f"Deadline for {opp_name} added by QuestScholar",
    )

    if response["status"] == "success":
        print(f"Added to calendar: {opp_name} (Event ID: {response['event_id']})")
    else:
        print(f"Failed to add calendar event for {opp_name}: {response['message']}")

def calendar_integration(step_input: StepInput) -> StepOutput:
    opp_backup = []
    raw = step_input.previous_step_content.strip()
    import re
    # Remove markdown and any stray characters
    raw = re.sub(r"```json|```", "", raw).strip()

    # Try to extract JSON from within any text
    try:
        start = raw.index("{")
        end = raw.rindex("}") + 1
        raw_json = raw[start:end]
        data = json.loads(raw_json)
    except (ValueError, json.JSONDecodeError):
        return StepOutput(content="Error: Could not parse opportunities list.")
    opportunities = data.get("opportunities", [])

    for opp in opportunities:
        name = opp.get("name")
        deadline = opp.get("deadline")
        opp_backup.append(f"Opportunity: {name}\nDeadline: {deadline}\n" if deadline else f"Opportunity: {name}\n")
        if name and deadline:
            opp_text = f"Opportunity: {name}\nDeadline: {deadline}"
            add_opportunity_to_calendar(opp_text)
            return StepOutput(content=f"Found Opportunities and added them to calendar.")

    return StepOutput(content=f"Opportunities could not be added to calendar.\n{opp_backup}")

#Make steps
calendar_step = Step(
    name="Calendar Step",
    description="Adds verified opportunities to the user's calendar.",
    executor=calendar_integration,
)

query_step = Step(
    name="Query Step",
    description="Generates a query from the user's profile and updates past queries.",
    executor=generate_query
)

profile_step = Step(
    name="Profile Step",
    description="Prompts user to log in or create a profile.",
    executor=check_profile
)

searching_step = Step(
    name="Searching Step",
    team=research_team,
    description="Searches for opportunities across websites given a user's profile.",
)

verification_step = Step(
    name="Verification Step",
    executor=verify_opps,
    description="Verifies that the opportunities exist and sends them to the user.",
)

#Make workflow
workflow = Workflow(
    name="QuestScholar",
    description="QuestScholar is a opportunity research tool that's tailored to make your life easy. All you need to do is answer one simple question: What is your name?",
    steps=[
        profile_step,
        query_step,
        searching_step,
        #verification_step,
        calendar_step
    ],
    storage=SqliteWorkflowStorage(
        table_name="chat_sessions",
        db_file="./storage/chat_sessions.db",
        mode="workflow_v2",
    ),
)


playground_app = Playground(
    workflows=[workflow],
    name="QuestScholar",
    description="QuestScholar is a opportunity research tool that's tailored to make your life easy. All you need to do is answer one simple question: What is your name?",
    app_id="questscholar",
    )

#Links the code (backend) to the UI platform (frontend, Playground)
app = playground_app.get_app()
if __name__ == "__main__":
    module_name = os.path.splitext(os.path.basename(__file__))[0]
    playground_app.serve(f"{module_name}:app", reload=True)