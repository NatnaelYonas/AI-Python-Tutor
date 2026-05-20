# AI Tutor for Introductory Python Programming

This project is an AI-powered tutor that helps beginner students learn Python programming.

## Features

The tutor supports the required core modules:

1. Concept Explainer
2. Code Example Generator
3. Error Debugger
4. Exercise Creator
5. Feedback Provider

## Tools Used

- Python
- Streamlit
- OpenAI API
- Large Language Model prompt engineering

## How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Set your API key:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

Run the app:

```bash
streamlit run app.py
```

## Example Questions to Test

Concept Explainer:

```text
Explain what a Python function does.
```

Code Example Generator:

```text
Show me an example of a for loop.
```

Error Debugger:

```text
Why does this code not work?

for i in range(5)
    print(i)
```

Exercise Creator:

```text
Give me a practice problem about while loops.
```

Feedback Provider:

```text
I wrote this answer: A variable stores information. Is that correct?
```

## Project Purpose

The purpose of this project is to demonstrate how an LLM can be used as a beginner-friendly Python tutor.
The system uses prompt engineering, intent detection, structured responses, and token tracking.