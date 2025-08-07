import requests
from bs4 import BeautifulSoup
from agno.tools import Toolkit
from agno.utils.log import logger
from typing import Dict, Any

class ScholarshipsWebTool(Toolkit):
    name = "ScholarshipsWebTool"
    description = "Searches for scholarships across websites using a keyword."
    parameters = {
        "type": "object",
        "properties": {},
        "required": []
    }

    def __init__(self):
        super().__init__()


    def scholarship_search(self, params: Dict[str, Any] = None) -> str:
        urls = [
            #"https://www.salliemae.com/scholarships/scholly?page=2",
            #"https://bigfuture.collegeboard.org/scholarship-search",
            #"https://bold.org/scholarships/2/",
            #"https://bold.org/scholarships/4/",
            #"https://bold.org/scholarships/5/",
            #"https://www.petersons.com/search/scholarship?awardtype=SCHOL",
            "https://bold.org/scholarships/by-type/merit-based/",
            "https://bold.org/scholarships/by-type/scholarships-for-low-income-students/",
            "https://bold.org/scholarships/by-type/american-scholarships/",
            "https://bold.org/scholarships/by-type/valedictorian-scholarships/",
            "https://bold.org/scholarships/by-type/interior-design-scholarships/",
            "https://www.scholarships.com/financial-aid/college-scholarships/scholarship-directory/school-year/high-school-senior",
        ]
        all_results = []
        for url in urls:
            results = self.search_website(url)
            all_results.extend(results)

        if not all_results:
            logger.info("ScholarshipsWebTool unsuccessful")
            return "No scholarships found."

        formatted = "\n".join([f"- {r['text']}: {r['url']}" for r in all_results[:10]])
        logger.info("ScholarshipsWebTool successfully retrieved.")
        return f"Scholarship results:\n{formatted}"

    def search_website(self, url: str):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')
            links = soup.find_all('a', href=True)
            keywords = ['scholarship', 'bursary', 'grant']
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
