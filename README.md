# Course Assistant

A course management assistant that works in natural language.
An LLM agent uses tools to read and update courses, assignments and notes, which are stored in JSON files.

## Requirements

- Python 3.10 or newer
- An Anthropic API key

## Setup (Windows)

```
git clone https://github.com/OfekGayero/ToolCallingProjectPartA.git
cd ToolCallingProjectPartA
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a file named `.env` in the main folder:

```
ANTHROPIC_API_KEY=your-key-here
```

## Run

```
python agent.py
```

The requests are in `main()` in `agent.py`. To run other requests, uncomment them there.

To test the tools directly, without the LLM:

```
python tools.py
```

Note: this can add a course to `data/courses.json`.

## Files

- `tools.py` - the seven tools
- `manual_loop.py` - the manual tool calling loop (stage 2). It may not run since the tools were converted to LangChain in stage 3.
- `agent.py` - the LangChain agent (stages 3-6)
- `data/` - the JSON data files
- `submission.pdf` - the submission page

## Authors

Ofek Gayero, Amit Garfel