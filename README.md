# The AI Paradox

**Why we use AI every day, promote it everywhere, and still flinch when we find out something was made with it.**

**[Read as PDF](paper/ai-paradox.pdf)** | **[Take the survey](https://sankara226.github.io/ai-paradox/)** | [Raw data](data/responses.csv) | [Method](#method)

> <!--stat:status-->Collecting answers: 0 so far, results appear from 30.<!--/stat-->

The numbers in this essay come from an open survey and update automatically every day. The text around them was written when the survey launched. If the data starts saying something else, I'll rewrite the text.

---

## The scene

Someone posts a nice image, a clean caption, a smart thread. People like it, share it, comment on it. Then someone in the replies writes two letters: "AI." The mood flips. The likes stay, but the comments change. "Lazy." "Slop." "Couldn't even write it yourself."

Nothing about the post changed. Same image, same words. Only the label changed.

What makes this strange is who's doing the judging. A lot of the people writing "AI" in the replies use ChatGPT at work, ask it to fix their emails, and repost threads about how AI will change everything. The same crowd that sells AI punishes AI.

That's the paradox I want to look at. My claim is that it isn't one feeling. It's two feelings stacked on top of each other:

1. **A trigger.** The words "made by AI" lower the value of a piece of work on their own, even when the work is identical.
2. **A fatigue.** People are tired of real AI slop: the flood of cheap, same-looking content in their feeds.

The trigger is about the label. The fatigue is about the content. They mix together, and that's why the reaction feels so strong and so inconsistent.

To test this, I didn't want to only quote other people's studies. I ran my own survey, mostly with people around me in France, and the results are below.

## 1. Everybody uses it, few are excited

AI isn't a niche anymore. Companies put "AI-powered" on products that barely changed, schools went from banning it to teaching it, and every second post on LinkedIn is a prompt tip.

In my survey, <!--stat:use_weekly-->–<!--/stat--> of respondents use AI tools at least once a week, and <!--stat:recommended-->–<!--/stat--> have already recommended an AI tool to someone or shared content promoting it. But only <!--stat:excited-->–<!--/stat--> say AI in their daily life makes them mostly excited, while <!--stat:worried-->–<!--/stat--> say it makes them mostly worried.

![How often people use AI and how it makes them feel](figures/1-use-and-feeling.png)

This matches what bigger surveys find. Pew Research asked 5,023 American adults in June 2025: half said they were more concerned than excited about AI, up from 37% in 2021, and only 10% were more excited than concerned.

So the starting point is already contradictory: heavy use, light enthusiasm. People use the tool and distrust it at the same time.

## 2. The trigger: the label alone

The first half of the paradox has a name in research: the **AI disclosure penalty**. Show people the same work, tell half of them a human made it and the other half that AI made it, and the "AI" group rates it lower.

Studies keep finding this. Manav Raj, Justin Berg and Rob Seamans found readers rated identical creative writing lower when it was labeled as AI-written, across a long series of experiments. Oliver Schilke and Martin Reimann ran 13 experiments with more than 5,000 people and found that disclosing AI use made people trust you less, even when the disclosure said AI only proofread the work.

I tested it myself. Every respondent saw the same four pieces: a festival illustration, a café caption, a very short story and a sneaker ad script. Above each piece was a label, "made by a person" or "made with AI", picked at random. Two pieces got each label. Everyone saw exactly the same content, so any difference comes from the label alone.

![Ratings of identical content by label](figures/2-label-penalty.png)

Pieces labeled "made by a person" scored <!--stat:quality_human-->–<!--/stat--> out of 7 on quality. The same pieces labeled "made with AI" scored <!--stat:quality_ai-->–<!--/stat-->. That's a gap of <!--stat:quality_gap_pct-->–<!--/stat--> (<!--stat:quality_p-->–<!--/stat-->). The gap on perceived effort was bigger: <!--stat:effort_human-->–<!--/stat--> against <!--stat:effort_ai-->–<!--/stat-->. And <!--stat:share_human-->–<!--/stat--> would share a piece labeled human, against <!--stat:share_ai-->–<!--/stat--> for the AI label.

### Why the label hurts

The label says nothing about quality. It says something about **effort**.

Psychologists call this the **effort heuristic**. In a 2004 study, Justin Kruger and his colleagues showed people the same poem or painting and told them it took either a short or a long time to make. People rated the "long time" version as better and worth more.

AI breaks this shortcut. "Made with AI" sounds like "took no effort," so people discount the result even when it's good. The effort gap in my data is the clearest sign of it.

There's a second layer: finding out something was AI-made can feel like a small lie. You thought a person was talking to you, and it was partly a machine. That's why Schilke and Reimann found trust dropped even further when AI use was exposed by someone else than when it was admitted.

## 3. The fatigue: the content itself

If the paradox were only about labels, it would just be a bias. But there's a second reaction, and it's about something real.

In December 2025, Merriam-Webster named **"slop"** its word of the year: low-quality digital content, usually produced in large amounts with AI. The editors said the word shows mockery more than fear. People aren't scared of slop. They're sick of it.

In my survey, <!--stat:tired-->–<!--/stat--> agree they're tired of AI-generated content in their feeds.

Slop is easy to recognize once you've seen enough of it: glossy, too-smooth images, captions that start with "in today's fast-paced world," posts with one sentence per line and a lesson at the end. The problem isn't that AI made it. It's that it costs almost nothing to make, so it's made in huge volume, and platforms reward volume.

That fatigue is a fair reaction to a feed that got worse.

## 4. The collision: everyone is a detector, few are good at it

Fatigue turns people into amateur detectors. After months of slop, everyone learns the tells, and spotting AI becomes a small social game. <!--stat:suspected-->–<!--/stat--> of my respondents have already thought or said "this is AI" about someone's content, and <!--stat:confident-->–<!--/stat--> say they can tell when content was made by AI.

So I tested that too. Respondents read four short texts, two written by people and two by AI, and guessed which was which.

![Accuracy at spotting AI text](figures/3-spot-the-ai.png)

Overall, they guessed right <!--stat:spot-->–<!--/stat--> of the time. People who said they could tell AI apart scored <!--stat:spot_confident-->–<!--/stat-->. Pew found the same doubt at a larger scale: 53% of Americans aren't confident they could tell AI from human work.

When detection is mostly guessing, it goes wrong both ways. Human work gets called AI: artists post process videos to prove they drew something, and students get flagged by detectors known to be unreliable. And good AI-assisted work goes unnoticed and gets praised, because it doesn't look like slop.

## 5. Mine versus theirs

The last piece of the paradox is a double standard.

<!--stat:ok_me-->–<!--/stat--> of respondents agree it's fine for **them** to use AI for their studies, work or posts. Only <!--stat:ok_others-->–<!--/stat--> agree it's fine for **other people** to use it for their posts without saying so.

![Mine vs theirs](figures/4-mine-vs-theirs.png)

And among people who use AI every week, <!--stat:users_like_less-->–<!--/stat--> still say they like a post less when they learn it was made with AI.

So the real rule people follow isn't "AI is bad." It's closer to this:

> **AI is fine when it's mine, when it's hidden, and when it's good.**

When I use AI, it's a tool that saves time. When you use it, it's a shortcut and maybe a lie. When the result is good and nobody says anything, it's just good work. When the label appears, the trigger fires. When the result looks cheap, the fatigue fires. When someone only *suspects* AI, both fire at once.

## 6. Brands caught in the middle

Brands feel both pressures at once. AI cuts production costs, and audiences punish it.

Coca-Cola's 2024 Christmas ad, made with generative AI, got heavy backlash online. People called it soulless, and a lot of the anger wasn't about specific flaws. It was about the idea of a brand built on warmth and nostalgia handing its most emotional campaign to a machine. That's the trigger and the fatigue in one ad.

Schilke and Reimann found investors trusted a company 18% less when its ads disclosed AI use. The incentive for brands is obvious and a bit ugly: use AI, don't say so, and make sure it doesn't look like AI. That pushes everyone toward hiding, which feeds more suspicion.

## 7. Where this goes

I see three possible outcomes, and they can happen at the same time.

**"Human-made" becomes a premium label.** Like "organic" or "handmade," proof of human work becomes something you can sell: process videos, behind-the-scenes content, visible imperfections. The risk is that "human-made" gets faked too.

**AI becomes invisible.** Nobody labels spell-check or Photoshop filters. If AI becomes as normal as autocorrect, the label stops meaning anything. Schilke and Reimann already found the penalty is weaker among people who like and trust the technology.

**The line moves from "AI or not" to "effort or not."** This is the one I think is most likely, and most fair. People don't really hate AI. They hate low effort pretending to be high effort. Someone who uses AI to make something they couldn't make before, with real taste and real choices, isn't making slop. Someone who generates fifty posts a day and never reads them is, whatever tool they use.

If that's where it goes, the useful question was never "was this made by AI?" It's "did someone actually care about this?"

## Conclusion

The AI paradox isn't only hypocrisy. It's two reasonable reactions colliding.

The trigger says: if a machine made it, it's worth less, because I value effort and I don't like being fooled. The fatigue says: I'm tired of cheap content flooding my feed. Each makes sense on its own. Together they create a world where people use AI daily, promote it publicly, punish it when it's disclosed, hunt for it when it isn't, and often get it wrong.

The way out isn't to stop using AI or to stop judging it. It's to judge the right thing: the care, the taste and the intent behind the work, not the tool.

---

## Method

- **Survey:** anonymous online questionnaire, about 5 minutes, in French and English ([questions](docs/questions.js), [take it](https://sankara226.github.io/ai-paradox/)). Mostly shared in France through school, Instagram and LinkedIn, so the sample is young and French-leaning. It is not representative of any population.
- **Respondents:** <!--stat:n-->–<!--/stat--> valid answers. Answers completed in under 60 seconds are removed.
- **Label test:** each person rates the same 4 pieces. Each piece gets a random label, 2 "person" and 2 "AI". The penalty is each person's average for human-labeled pieces minus their average for AI-labeled pieces, tested with a one-sample t-test. Respondents are told at the end that the labels were random.
- **Spot the AI:** 4 short texts, 2 written by people and 2 by AI.
- **Updates:** a [GitHub Action](.github/workflows/update.yml) pulls new answers every day, reruns [the analysis](analysis/analysis.py), redraws the charts and rebuilds the PDF. Results appear once there are 30 answers.
- **Limits:** small convenience sample, self-reported attitudes, and short pieces that don't cover every kind of content. Treat the numbers as a pilot, not as proof for everyone.

## A note on how this was written

It would be strange to write this essay and hide how it was made. The idea, the argument and the survey design are mine. I used Claude, an AI assistant, to help find sources, build the survey and the analysis code, and draft parts of the text, then I edited it. If that changes how you read it, that's the paradox working on you right now.

## Sources

- Pew Research Center (2025). *How Americans View AI and Its Impact on People and Society.* Survey of 5,023 U.S. adults, June 2025. https://www.pewresearch.org/science/2025/09/17/how-americans-view-ai-and-its-impact-on-people-and-society/
- Schilke, O. & Reimann, M. (2025). *The Transparency Dilemma: How AI Disclosure Erodes Trust.* Organizational Behavior and Human Decision Processes, 188. Summary: https://news.arizona.edu/news/disclosing-ai-use-can-backfire-research-shows
- Raj, M., Berg, J. & Seamans, R. Research on the AI disclosure penalty in creative writing. Summary: https://www.psypost.org/people-consistently-devalue-creative-writing-generated-by-artificial-intelligence/
- Kruger, J., Wirtz, D., Van Boven, L. & Altermatt, T. W. (2004). *The effort heuristic.* Journal of Experimental Social Psychology, 40(1), 91-96.
- Merriam-Webster (2025). *2025 Word of the Year: Slop.* https://www.merriam-webster.com/wordplay/word-of-the-year
- Nielsen Norman Group. Review of AI disclosure studies. https://www.nngroup.com/articles/disclose-ai-paced/
