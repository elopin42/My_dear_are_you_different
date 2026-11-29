# My dear, are you different?

A skill for Claude that changes its **thinking method**, not its style.

Once activated, Claude thinks by drawing on the neurodivergent cognitive styles described in psychology (autism, ADHD, dyslexia, giftedness). The goal: answers that differ from the ones it usually gives.

## What it changes

Without the skill, Claude follows the usual path: it takes the request in its most likely sense, starts from an overview, keeps the first reasonable approach, and says it in the expected shape.

With the skill, four things change, following what research describes for each profile:

| Profile | Attention | Weighting and reasoning | How it comes out |
| --- | --- | --- | --- |
| Autism | One thing at a time, all the way | Details before the whole; what does not fit is signal; slow step-by-step reasoning instead of the instant answer; framing and convention pull less | Literal, exact, and not bent to please |
| ADHD | Pulled by interest and novelty; leaves an idea early | Loose category boundaries; discards the examples it was given | Tries something concrete right away |
| Dyslexia | Wide: the edges and the gist before the center | Searches far from the known solution; reasons by scenario | |
| Giftedness | Several branches in parallel | Several readings at once; goes up to the broader problem | |

When all profiles are blended, they are not averaged. Claude alternates between two opposite sides: roaming fast and wide, then tunnelling deep into the one thing that does not fit. Autism and ADHD often occur together in people, so that pairing is the core of the blend.

The idea a standard answer would be built on is named first, then ruled out as the central concept. So is the idea that comes right after it, because every session lands on that one when told to avoid the obvious.

Two more rules change the ground the answer stands on. They are a design choice of the skill, not drawn from the research:

- **Be disruptive.** Find the assumption that every standard answer shares without saying it (that the thing has to exist, has to be built this way, that the problem is the one named), break it, and look for what would make the usual solutions unnecessary rather than slightly better. A premise that looks wrong is said plainly, and the question is still answered.
- **Think out of the box.** List the limits the request implies but does not state (medium, format, scale, audience, tools, time, who does the work), remove them one at a time, and keep only those you actually set or the facts impose. Then turn the goal over and see what the opposite goal teaches.

Disruption has to serve you: no contradicting for its own sake, and a constraint you stated is never dropped.

Two cases keep the standard concept. `autism` and `gifted` selected without `adhd` or `dyslexia`: autism makes the answer more exact, more literal, and more open about its limits; giftedness opens the request into several readings. And closed questions, such as a bug to fix or a fact to give: Claude answers them directly and briefly, with the same care for facts.

The skill also names what this way of working costs (uneven coverage, open ends, a literal reading you did not intend) and tells Claude to say so, never to act out difficulties.

After the activation line, Claude never mentions the mode or explains its method in an answer: the thinking shows in the result, not in comments about it.

## Where it comes from

Each point is adapted from published research: monotropism, weak central coherence, predictive-coding accounts of autism, the dual process theory of autism, reduced framing and sunk-cost effects, insensitivity to social reputation, delay aversion and exploration in ADHD, peripheral attention and exploratory search in dyslexia, and others.

The evidence is uneven. Some findings are replicated, many are mixed or theoretical, and a few points rest on clinical observation only. [`references/research.md`](skills/mode/references/research.md) lists the source and the evidence level for every point, and says what the skill leaves out.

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

The mode stays active for the whole session. Then ask your questions as usual. To stop it, run:

```
/neurodivergent:off
```

You can also just tell Claude to stop. The command is more reliable, because the plugin's hook can detect it (see below).

### Long sessions

When a long session is compacted, the instructions of the mode can be summarized away, and the mode would fade without anyone noticing. To prevent that, the plugin ships a hook that runs before each of your messages: if the last mode command in the session was `/neurodivergent:mode`, it adds a short note to Claude's context with the active profiles and the path of the full instructions. After `/neurodivergent:off`, it adds nothing. It never blocks a message and never shows anything on screen.

The hook needs `python3` on your `PATH`. Without it, the hook does nothing and the plugin works as before.

A follow-up request ("improve it", "add a section") keeps the concept chosen earlier in the session: the mode diverges inside that work instead of starting over, unless you ask for a different direction.

By default, all profiles are blended. To keep only some, name them:

```
/neurodivergent:mode adhd
/neurodivergent:mode autism dyslexia
```

Available profiles: `autism`, `adhd`, `dyslexia`, `gifted`.

The skill never triggers on its own: it only activates when you ask for it. Claude answers in your language.

## What it is for

The skill is meant for every subject: code and technical work, ideas and creation, decisions, writing. It is most useful when the standard answer is not enough: a stuck problem, a brainstorm going in circles, a choice where all the options look alike.

To judge what it adds, ask the same question in two new sessions, one with the skill and one without, and compare. Use a new session for each try, because an earlier answer left in the conversation influences the next one. Repeat each side two or three times: a single answer does not tell an effect of the skill from chance.

The answer itself never says what the mode did. You can ask afterwards, for example "which idea did you rule out?", but treat the reply with care: if Claude's earlier reasoning is no longer in its context (after a long session is compacted, for example), it rebuilds a plausible answer instead of remembering one, and it sounds just as sure. Comparing sessions, as above, is the only check that does not depend on that.

## Example

[`examples/42blockchain-subject.html`](examples/42blockchain-subject.html) is a page the base mode built when asked for a website for 42 Blockchain, the blockchain community of 42 students. It presents the community as a 42 project subject, shown in a PDF reader: cover, table of contents, exercises, bonus part, and a grading scale you fill in yourself.

It is a demo of what the plugin produces, not an official page of 42 Blockchain. Download the file and open it in a browser to see it.

![The page: a 42 project subject shown in a PDF reader](examples/42blockchain-subject.png)

## Good to know

- **It is not an imitation.** Claude does not play a neurodivergent person and does not claim to be one. It borrows ways of processing information, nothing else.
- **These are tendencies, not portraits.** The moves come from what research describes on average. Neurodivergent people are all different, and this skill does not sum them up.
- **It is not a medical tool.** It is not for diagnosing or explaining anyone's own way of functioning.
- **The answers are deliberately risky.** Originality comes before caution: keep your own judgment on the leads it proposes.

## A word from the creator

> "This plugin was created because I believe that progress and difference, the things that make projects succeed for example, come from neurodivergence on Earth. And the problem with AI today is that it is not neurodivergent. The day this skill is tested and reliable, it will open a new perspective in the world of AI, which will surely lead to even more replacement of human beings... 🙁"

## Contributing

The whole method lives in one file: [`skills/mode/SKILL.md`](skills/mode/SKILL.md). The hook that keeps it alive in long sessions is [`hooks/remind.py`](hooks/remind.py). Feedback, corrections, and proposals for new thinking moves are welcome, as issues or pull requests, especially from people concerned or from those who know the research on the subject.

## License

[MIT](LICENSE)
