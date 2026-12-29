from agentic_research_system.features.tools.tools import web_search, scrape_url

def main() -> None:
    print("Hello from agentic-research-system!")
    output_search = web_search("What is the most expesive asset?")
    output_scrape = scrape_url("https://www.thegamer.com/yu-gi-oh-tcg-most-valuable-cards-valiant-smashers")

    print(output_scrape)

