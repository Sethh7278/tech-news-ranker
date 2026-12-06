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
top_article = (fetch_articles(urls)[0])
# Saving the top 5 articles in a list
top_5_articles = fetch_articles(urls)[:5]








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
    parsed = (client.responses.parse(
        model="gpt-4o-mini",
        instructions = f"""
        You analyse tech news articles for people who want to stay up to date
        with what is happening in the tech world.

        For each article, you will:
        - write a 1-2 sentence summary
        - choose one category
        - list the companies mentioned
        - explain the impact, then give an impact score from 1 to 5

        Rules:
        - Only use information from the article's title and summary. Do not add
        details, opinions or claims that are not in the input.
        - Do not list the publisher (for example The Verge) as a company
        mentioned, unless the article is actually about them.
        - If no companies are mentioned, return an empty list.
        - Most articles score 1-3. Only give a 4 or 5 when the article clearly
        matches that level's description in the rubric.
        - Deals, gift guides, reviews and opinion pieces usually score 1.
        - In the impact reason, say which rubric level the article matches and
        why, using the rubric's wording.

        Rubric:
        {rubric}
        """,

        input= ArticleDict,
        text_format=ArticleAnalysis,
        temperature = 0
    ).output_parsed)
    return parsed



def analyse_article(article):
    # Build a labelled string from the fields the model needs.
    # Single quotes inside the f-string avoid clashing with the outer quotes.
    article_text = (
        f"Title:\n{article['title']}\n\n"
        f"Summary:\n{article['summary']}"
    )
    return parse_llm_response(article_text)

article1 = ArticleAnalysis(summary= "The Nape Pro was Keychron's first trackball device that was introduced at CES 2026 with a slim and compact design allowing it to be positioned right up against a keyboard",
                          category="Emerging Technology", companies_mentioned=["Logitech", "Keychron"], impact_reason="New Emerging technology", impact_score=2)
article2 = ArticleAnalysis(summary= "Companies_mentioned test with no entry",
                          category="Emerging Technology", companies_mentioned=[], impact_reason="New Emerging technology", impact_score=2)
# article3 = ArticleAnalysis(summary= "Companies_mentioned test with None entry should error",
#                           category="Emerging Technology", companies_mentioned=["apple", None], impact_reason="New Emerging technology", impact_score=2)

# print(article2)
# print(ArticleAnalysis.model_json_schema())
# print(analyse_article(top_article["title"]))

# Testing 5 articles
top_5_summerised_articles = []
for article in top_5_articles:
    result = (analyse_article(article))
    top_5_summerised_articles.append(result)
    if result is not None:
        print(f"{article['title']}: Score: {result.impact_score} , Category[{result.category}] | Summary: '{result.summary}'")
    