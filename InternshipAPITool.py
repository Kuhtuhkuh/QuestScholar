from agno.tools import Toolkit
from typing import Dict, Any
import requests
from agno.utils.log import logger

class InternshipAPITool(Toolkit):
    name = "InternshipAPITool"
    description = "Searches for internships using a keyword."

    parameters = {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Search term for internships"
            }
        },
        "required": ["query"]
    }

    @property
    def function_schema(self):
        return {
            "name": self.name,
            "description": self.description,
            "parameters": self.parameters
        }

    def __init__(self):
        super().__init__()
        self.api_key = "46d725763cmsh155420d388c2619p15e604jsn0f628604b8db"
        self.base_url = "https://internships-api.p.rapidapi.com/active-jb-7d"

    def __call__(self, params: Dict[str, Any]) -> Any:
        query = params["query"]
        headers = {
            "X-RapidAPI-Key": self.api_key,
            "X-RapidAPI-Host": "internships-api.p.rapidapi.com"
        }
        response = requests.get(self.base_url, headers=headers, params={"query": query})

        if response.status_code == 200:
            data = response.json()
            filtered = [item for item in data if query.lower() in item.get("title", "").lower()]
            return filtered if filtered else {"error": "No matching internships found."}
        else:
            logger.info("InternshipAPITool unsuccessful.")
            return {"The API call failed. Error": response.text}
