import os
import requests
import trafilatura
import re

from tavily import TavilyClient
from dotenv import load_dotenv
from rich import print
from bs4 import BeautifulSoup
from readability import Document
from langchain.tools import tool

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

@tool
def web_search(query: str) -> str: 
    """Search the web using Tavily and return relevant search results."""
    response = tavily_client.search(query=query, max_results=1)
    results = response["results"]
    out = []



    for result in results:
        out.append(
            f"Title: {result['title']}\nURL: {result['url']}\nSnippet: {result['content']}\n"
        )

    return "\n ---- \n" . join(out)

@tool
def scrape_url(url: str) -> str:
    """Scrape a webpage and extract its readable text content."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        ),
        "Accept-Language": "en-US, en;q=0.9",
        "Referer": "https://www.google.com/",
    }

    try:
        response = requests.get(
            url=url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        html = response.text

        
        # Strategy 1
        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=False
        )

        if extracted and len(extracted.strip()) > 200:
            cleaned = re. sub(r'\s+', '', extracted)
            return cleaned[:5000]


        # Strategy 2
        doc = Document(html)
        clean_html = doc.summary()

        soup = BeautifulSoup(clean_html, "html.parser")

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        if text and len(text.strip()) > 200:
            cleaned = re. sub(r'\s+', ' ', text)
            return cleaned[:5000]

        
        # Strategy 3
        soup = BeautifulSoup(clean_html, "html.parser")
        
        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)
        cleaned = re.sub(r'\s+', ' ', text)

        if cleaned:
            return cleaned[:5000]

        return "Could not extract meaningful content from the page."
    
    except requests.exceptions. Timeout:
        return "Request timed out while scraping the URL."

    except requests.exceptions.HTTPError as e:
        return f"HTTP error occurred: {str(e)}"

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"