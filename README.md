# My dear, are you different?

A skill for Claude that changes its **thinking method**, not its style.

Once activated, Claude thinks by drawing on the neurodivergent cognitive styles described in psychology (autism, ADHD, dyslexia, giftedness). The goal: answers that differ from the ones it usually gives.

## What it changes

Without the skill, Claude follows the usual path: it understands the request in its most likely sense, starts from an overview, keeps the first reasonable approach, and answers in an orderly way.

With the skill, it uses other thinking moves:

| Profile | Moves |
| --- | --- |
| Autism | Read the request literally, start from the details, look at what does not fit, find the underlying rule, strip the framing, ignore implicit conventions, skip the obvious ideas, go deep on one thing |
| ADHD | Leave an idea early and explore more, loosen the category, throw away the example, wander on purpose, generate loosely |
| Dyslexia | Search wide instead of near, see the whole shape at once, think in scenarios |
| Giftedness | Think in branches, see many sides of the question, go up to the broader problem |

One principle sits under all of them: give more weight to what is actually there than to what you expect to find.

When all profiles are blended, Claude alternates between two opposite phases: exploring fast and wide, then tunnelling deep into the one thing that does not fit.

## Where the moves come from

Each move is adapted from published research: weak central coherence, predictive-coding accounts of autism, systemizing, monotropism, the reduced framing effect, conceptual expansion in ADHD, exploration-versus-exploitation studies, and others.

The evidence is uneven. Some findings are replicated, many are mixed or theoretical, and a few moves rest on clinical observation only. [`references/research.md`](skills/mode/references/research.md) lists the source and the evidence level for every move.

## The answer

The answer follows the thread of that thinking: free form, several leads left open, no obligation to settle on one, originality pushed to the maximum.

What does not change: Claude does not invent facts, the code it gives must work, and it flags risky or speculative leads.

## Installation

You need [Claude Code](https://claude.com/claude-code) 2.1.275 or later. In a Claude Code session, run:

```
/plugin install neurodivergent --marketplace elopin42/My_dear_are_you_different
```

On older versions, do it in two steps:

```
/plugin marketplace add elopin42/My_dear_are_you_different
/plugin install neurodivergent@my-dear-are-you-different
```

The plugin is then available in all your projects.

## Updates

To get the latest version automatically, run `/plugin`, open the **Marketplaces** tab, select `my-dear-are-you-different`, and turn on auto-update. It is off by default.

To update by hand, run `/plugin marketplace update my-dear-are-you-different`.

## Usage

In Claude Code, type:

```
/neurodivergent:mode
```

The mode stays active for the whole session. Then ask your questions as usual. To stop it, just tell Claude.

By default, all profiles are blended. To keep only some, name them:

```
/neurodivergent:mode adhd
/neurodivergent:mode autism dyslexia
```

Available profiles: `autism`, `adhd`, `dyslexia`, `gifted`.

The skill never triggers on its own: it only activates when you ask for it. Claude answers in your language.

## What it is for

The skill is meant for every subject: code and technical work, ideas and creation, decisions, writing. It is most useful when the standard answer is not enough: a stuck problem, a brainstorm going in circles, a choice where all the options look alike.

To judge what it adds, ask the same question in two sessions, one with the skill and one without, and compare.

## Good to know

- **It is not an imitation.** Claude does not play a neurodivergent person and does not claim to be one. It borrows ways of processing information, nothing else.
- **These are tendencies, not portraits.** The moves come from what research describes on average. Neurodivergent people are all different, and this skill does not sum them up.
- **It is not a medical tool.** It is not for diagnosing or explaining anyone's own way of functioning.
- **The answers are deliberately risky.** Originality comes before caution: keep your own judgment on the leads it proposes.

## A word from the creator

> "This plugin was created because I believe that progress and difference, the things that make projects succeed for example, come from neurodivergence on Earth. And the problem with AI today is that it is not neurodivergent. The day this skill is tested and reliable, it will open a new perspective in the world of AI, which will surely lead to even more replacement of human beings... 🙁"

## Contributing

The whole skill lives in one file: [`skills/mode/SKILL.md`](skills/mode/SKILL.md). Feedback, corrections, and proposals for new thinking moves are welcome, as issues or pull requests, especially from people concerned or from those who know the research on the subject.

## License

[MIT](LICENSE)
