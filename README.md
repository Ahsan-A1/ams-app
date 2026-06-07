# Adverse Media Screening tool

## Setup

```bash
# 1. Install dependencies (uv manages the virtualenv)
uv sync

# 2. Install the headless browser (required — fetching uses Playwright)
uv run playwright install chromium

# 3. Add your Anthropic API key to
.env
```

## Run

```bash
uv run main.py -n "Tony Blair" -d "6 May 1953" -u "https://www.theguardian.com/commentisfree/2026/may/27/tony-blair-strong-diagnosis-deluded-prescription-britain-artificial-intelligence"
```

- `-n` / `--name` — full name 
- `-d` / `--dob` — date of birth (any format)
- `-u` / `--url` — news article URL

## How it works

Given a person and an article URL, the tool runs three steps:

1. **Fetch** (`news_client.py`) — a headless Chromium browser (Playwright)
   renders the page, so JavaScript-built pages and cookie/consent walls still
   resolve. `trafilatura` then extracts the clean article body, title, and
   publication date (stripping nav, ads, and reader comments).

2. **Assess** (`screener.py`) — one structured LLM call (a forced tool call, so
   the output is always schema-valid) returns two verdicts, each with a written
   justification:
   - **Match** — `YES | NO | UNSURE`: is the article about *this* person? The
     model is given the name, the DOB as entered, today's date, and the
     article's publish date, and works out the person's likely age to
     corroborate identity. It is robust to messy data — nicknames/initials
     (James→Jim), a middle name used as the given name, and foreign-language
     articles.
   - **AMS** — `POSITIVE | NEGATIVE | NEUTRAL | UNSURE`: how the article
     portrays the matched person.

3. **Decide** — the tool prints both verdicts and a derived **Action**:
   `REVIEW` or `DISREGARD`.

**Two-model cascade.** The first pass runs on a cheap, fast model (Haiku). If
either verdict comes back `UNSURE`, it escalates to a stronger challenger model
(Opus) for a second opinion — spending the expensive model only where it's
needed. Ideally a different LLM provider would work better as there is evidence that having different models answering the same question gives a better result

## Future improvements

- **Richer identity inputs.** Name and date of birth alone leave gaps when
  disambiguating people. Accepting extra context — such as an associated
  company or employer — would make matching considerably more reliable.
- **Authoritative registries as a fallback.** When an article doesn't provide
  enough to confirm identity, cross-check the person against official registries
  (e.g. Companies House) before deferring to a human.
- **Agentic lookups of known sources.** Use an agent driving a browser-automation
  library (e.g. browser-use) to search structured information sources such as
  FINRA BrokerCheck for corroborating detail.
- **Integrate existing AMS vendors.** Commercial adverse-media providers already
  solve parts of this problem and could be incorporated as an additional signal.
