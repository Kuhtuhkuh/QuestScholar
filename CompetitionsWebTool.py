import requests
from bs4 import BeautifulSoup
from agno.tools import Toolkit
from agno.utils.log import logger
from typing import Dict, Any

class CompetitionsWebTool(Toolkit):
    name = "CompetitionsWebTool"
    description = "Searches for competitions across websites using a keyword."
    parameters = {
        "type": "object",
        "properties": {},
        "required": []
    }

    def __init__(self):
        super().__init__()


    def competition_search(self, params: Dict[str, Any] = None) -> str:
        urls = [
            "https://www.polygence.org/blog/competitions-high-school-students",
            "https://www.polygence.org/subjects/music-research",
            "https://www.polygence.org/subjects/literature-research",
            "https://www.polygence.org/subjects/arts-research",
            "https://mlh.io/seasons/2026/events",
            "https://blog.collegevine.com/writing-competitions-for-high-school-students#competitions",

        ]
        all_results = []
        for url in urls:
            results = self.search_website(url)
            all_results.extend(results)

        if not all_results:
            logger.info("CompetitionsWebTool unsuccessful")
            return "No competitions found."

        formatted = "\n".join([f"- {r['text']}: {r['url']}" for r in all_results[:10]])
        logger.info("CompetitionsWebTool successfully retrieved.")
        return f"Competition results:\n{formatted}"

    def search_website(self, url: str):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            links = soup.find_all('a', href=True)
            keywords = ['competition', 'hackathon', 'challenge']
            results = []

            for link in links:
                href = link['href']
                text = link.get_text(strip=True)
                if any(keyword in href.lower() or keyword in text.lower() for keyword in keywords):
                    full_url = href if href.startswith('http') else requests.compat.urljoin(url, href)
                    results.append({'text': text, 'url': full_url})

            return results
        except requests.RequestException as e:
            logger.warning(f"Error accessing {url}: {e}")
            return []
