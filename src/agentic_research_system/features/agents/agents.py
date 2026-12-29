import os
import certifi
import requests
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent
from langsmith import Client

from agentic_research_system.features.tools.tools import web_search, scrape_url

os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_MODEL_OPENAI=os.getenv("LLM_MODEL_OPENAI")

# LLM
llm = ChatOpenAI(
    model=LLM_MODEL_OPENAI,
    temperature=0,
    api_key=OPENAI_API_KEY
)

#Search Agent
def build_search_agent():
    global create_agent
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="search only for a single source do not run the tool multiple times run it ONCE"
    )

def build_reader_agent():
    global create_agent
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )



writer_prompt = ChatPromptTemplate.from_messages ([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", 
     """Write a detailed

        Topic: {topic}

        Research Gathered:
        {research}

        Structure the report as:
        - Introduction
        - Key Findings (minimum 3 well-explained points)
        - Conclusion
        - Sources (list all URLs found in the research)
        Be detailed, factual and professional.
    """)
])

critic_prompt = ChatPromptTemplate.from_messages ([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.
        Respond in this exact format:

        RESEARCH REPORT:
        {report}
        
        Score: X/10

        Strengths:

        Areas to Improve:

        ...

        One line verdict:
        ...
    """)
])

wrtier_chain = writer_prompt | llm | StrOutputParser()
critic_chain = critic_prompt | llm | StrOutputParser()