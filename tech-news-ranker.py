from feedparser import parse
from bs4 import BeautifulSoup
from pydantic import BaseModel, PositiveInt, Field
from typing import Literal
from openai import OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path


load_dotenv()


# Adding API key for the OpenAI api
client = OpenAI(
    api_key = os.environ.get("OPEN_AI_KEY")
)

# Loading the rubric file so the LLM understands the instructions

def load_file(rubric):
    # opening the file and setting it to a variable
    file = Path(rubric)
    # Storing the content of the file in a variable named "content" and returning it
    content = file.read_text(encoding="utf-8")
    return content

rubric = load_file("rubric.md")

def fetch_articles(feed_urls):
    articles = []
    for url in feed_urls:
        source = parse(url)
        for entry in source.entries:
            article = {
                "feed": source.feed.get("title"),
                "title": entry.get("title"),
                "author": entry.get("author"),
                "summary": BeautifulSoup(entry.get("summary", ""), "html.parser").get_text()[:300],
                "published": entry.get("published"),
                "link": entry.get("link")
            }    
            articles.append(article)


    return articles
urls = ["https://www.theverge.com/rss/index.xml"]
test = (fetch_articles(urls)[0])

# Creating a pydantic model for the analysed articles
class ArticleAnalysis(BaseModel):
    summary : str
    # Ensuring the category falls into the given categories
    category: Literal["AI", "Hardware", "Security", "Emerging Technology", "Business", "Software", "Other" ]
    companies_mentioned: list[str]
    impact_reason: str
    impact_score: PositiveInt = Field(le=5)

#Parse response using OpenAI gpt
def parse_llm_response(ArticleDict):
    return (client.responses.parse(
        model="gpt-4o-mini",
        instructions=f"Extract the information and add it to the format using the system in {rubric}",
        input= ArticleDict,
        text_format=ArticleAnalysis,
        temperature = 0
    ).output_parsed)


def analyse_article(article):
    analysed_article = parse_llm_response(article)
    return analysed_article

article1 = ArticleAnalysis(summary= "The Nape Pro was Keychron's first trackball device that was introduced at CES 2026 with a slim and compact design allowing it to be positioned right up against a keyboard",
                          category="Emerging Technology", companies_mentioned=["Logitech", "Keychron"], impact_reason="New Emerging technology", impact_score=2)
article2 = ArticleAnalysis(summary= "Companies_mentioned test with no entry",
                          category="Emerging Technology", companies_mentioned=[], impact_reason="New Emerging technology", impact_score=2)
# article3 = ArticleAnalysis(summary= "Companies_mentioned test with None entry should error",
#                           category="Emerging Technology", companies_mentioned=["apple", None], impact_reason="New Emerging technology", impact_score=2)

# print(article2)
# print(ArticleAnalysis.model_json_schema())
print(analyse_article(test["title"]))