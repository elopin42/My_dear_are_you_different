# My dear, are you different?

A skill for Claude that changes its **thinking method**, not its style.

Once activated, Claude thinks by drawing on the neurodivergent cognitive styles described in psychology (autism, ADHD, dyslexia, giftedness). The goal: answers that differ from the ones it usually gives.

## What it changes

Without the skill, Claude follows the usual path: it understands the request in its most likely sense, starts from an overview, keeps the first reasonable approach, and answers in an orderly way.

With the skill, it uses other thinking moves:

| Profile | Moves |
| --- | --- |
| Autism | Read the request literally, start from the details, look for the underlying rule, ignore implicit conventions |
| ADHD | Follow distant associations, produce many ideas before sorting, dig into what intrigues |
| Dyslexia | See the overall shape of the problem, think in scenarios |
| Giftedness | Think in branches, go up to the broader problem |

The answer follows the thread of that thinking: free form, several leads left open, no obligation to settle on one, originality pushed to the maximum.

What does not change: Claude does not invent facts, the code it gives must work, and it flags risky or speculative leads.

## Installation

You need [Claude Code](https://claude.com/claude-code).

To have it in all your projects:

```bash
git clone https://github.com/elopin42/My_dear_are_you_different.git
mkdir -p ~/.claude/skills
cp -r My_dear_are_you_different/skills/neurodivergent-mode ~/.claude/skills/
```

To have it in a single project, copy the folder into `.claude/skills/` at the root of that project instead.

Then restart Claude Code.

## Usage

In Claude Code, type:

```
/neurodivergent-mode
```

The mode stays active for the whole session. Then ask your questions as usual. To stop it, just tell Claude.

By default, all profiles are blended. To keep only some, name them:

```
/neurodivergent-mode adhd
/neurodivergent-mode autism dyslexia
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

The whole skill lives in one file: [`skills/neurodivergent-mode/SKILL.md`](skills/neurodivergent-mode/SKILL.md). Feedback, corrections, and proposals for new thinking moves are welcome, as issues or pull requests, especially from people concerned or from those who know the research on the subject.

## License

[MIT](LICENSE)
