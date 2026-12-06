# tech-news-ranker
An AI agent that sorts and summarises recent news reports in the tech world

# Commit 1

Commit 1 is a simple function that takes atricles from a news website and returns them to the terminal.
It also uses BeautifulSoup4 to remove all of html and return only english




# Score Rankings

### Self Scored
1: The uncredited father of the CD has died:  , Other | James T. Russell, the uncredited inventor of the CD, has passed away. He proposed the concept of using a beam of light to store music digitally in 1964 and developed an error correction process for digitally encoded music.
Self rank = 1, Although he is an important figure who revalutionised technology, him dying has little effect on current Technology.
2: YouTube is demonetizing AI music:  , Business | YouTube is demonetizing AI-generated music, following similar actions by other streaming platforms like Tidal and Deezer, and is introducing a tool to detect AI likenesses.
Self rank 3 = Youtube demonetizing AI music is important as it will effect people who are using AI to create content, although this is just music at the moment, an introduction of a AI detection tool might lead to demonitisation on all AI content.
3: Framework’s Laptop 12 is still flawed but it’s more fun with Linux:  , Hardware | Framework's Laptop 12 offers a unique modular design and easy repairability, but users may find the experience less enjoyable with Windows 11 compared to Linux. Self rank = 1, only really effects people interested in framework
4: There are too many yearly app recaps:  , Other | The article discusses the prevalence of yearly app recaps and introduces 'The Stepback,' a weekly newsletter that highlights essential tech stories. Self rank = 1, Important for people who want to be up to date with tech news, similar to this application haha.
5: Brooklyn art space faces backlash after hosting Palantir holiday party:  , Other | Pioneer Works, a non-profit arts venue in Brooklyn, is under fire for hosting a holiday party for Palantir, leading to backlash from artists and the cancellation of its Press Play event. Self rank = 1, not tech related and holds little importance to most people.

### Prompt Scores
| # | Article | My score | Old prompt | New prompt |
|---|---|---|---|---|
| 1 | Father of the CD has died | 1 | 3 | 2 |
| 2 | YouTube demonetizing AI music | 3 | 4 | 3 |
| 3 | Framework Laptop 12 with Linux | 1 | 3 | 2 |
| 4 | Too many yearly app recaps | 1 | 2 | 1 |
| 5 | Palantir party backlash | 1 | 3 | 2 |

|  | Old prompt | New prompt |
|---|---|---|
| Exact matches | 0/5 | 2/5 |
| Within 1 point | 2/5 | 5/5 |
| Average gap from my score | +1.6 | +0.6 |

The results clearly show the new prompt outperforming the old prompt on all accounts. The new prompt needs a little bit of work on how it ranks irrelevant articles, due to it giving a 2 instead of a 1. This is a problem with the rubric as opposed to the agent, with the agent just doing as its told.

#### Rubric update

Old score 1 ranking: 
1. Minor product updates, other information that is not overly important. Example headline: “Apple may factor parking into Apple Maps arrival time estimates” This is information that could be important to smaller demographics or unimportant to an overall larger demographic.
2. New score 1 Rubric ranking:
"Not really related to tech news, or news with almost no effect on tech such as minor updates, reviews, opinion pieces, obituaries, and stories only loosely connected to tech".