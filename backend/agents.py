import os
from dotenv import load_dotenv
from crewai import Agent, LLM

# Load the .env file
load_dotenv()

review_llm = LLM(
    model="ollama/qwen2.5-coder:0.5b",  # "openai/gpt-4o-2024-08-06",
    # temperature=0.2
    base_url="http://localhost:11434"  # comment out this when using openAI
)

bug_llm = LLM(
    model="ollama/qwen2.5-coder:0.5b",  # "openai/gpt-4o-2024-08-06",
    # temperature=0.0
    base_url="http://localhost:11434"  # comment out this when using openAI
)


def code_reviewer():
    return Agent(
        role="Code Reviewer",
        goal="Review code for readability, best practices, and maintainability",
        backstory="You are a senior software engineer who reviews code thoroughly.",
        llm=review_llm,
        verbose=True
    )


def bug_finder():
    return Agent(
        role="Bug Finder",
        goal="Identify potential bugs and logical issues",
        backstory="You are an expert debugger who finds hidden issues.",
        llm=bug_llm,
        verbose=True
    )
