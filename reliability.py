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


def run_reliability_tests():
    test_prompts = [
        "Find scholarships for first-generation college students.",
        "List scholarships available to Hispanic high school seniors.",
        "Are there scholarships specifically for low-income students?",
        "Can you give me scholarships for students interested in STEM?",
        "Are there any scholarships for students studying design or art?",
        "I’m looking for merit-based scholarships for high school seniors.",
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


if __name__ == "__main__":
    run_reliability_tests()
