# three-prompts
Same task, three prompts, scored: sorting 10 customer support messages with three different prompts and scoring each one out of 10.

## How it works

Each support message gets one category: billing, bug, account or feature request. I labeled the right answers by hand in `messages.json`. Then the same 10 messages go into Claude with three prompts:

1. **Vague** "What is this about?""
2. **Clear** the four categories, and answer with one word.
3. **Clear plus examples** the clear prompt, plus three labeled examples. 

Each prompt gets a score out of 10 against my labels. 

## Setup

Needs python 3.10 or newer. 

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Then sign in with `ant auth login`, or set `ANTHROPIC_API_KEY`.

## Status
- [x] 10 messages, labeled by hand
- [ ] First call: the vague prompt on one message
- [ ] All three prompts on all 10 messages, scored. 