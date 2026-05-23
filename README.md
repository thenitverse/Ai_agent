# AI Bug Fixing Agent

This project is a simple AI agent I made in Python that can help find and fix bugs in code.

The main idea is that instead of only giving text responses, the agent can actually use a few tools to look at files, run code, and make changes. 
For this project, I used a calculator program with a bug in it and had the agent fix the problem.

## What it can do

The agent can:

- read files
- check what files are in a directory
- run Python files
- write changes to a file

## Example bug

One example was this math expression:

3 + 7 * 2

The calculator was giving the wrong answer because of a bug, and the agent was able to update the code so it worked correctly.

## How to run it

Run the main project with:

uv run main.py

Run the calculator with:

uv run calculator/main.py "3 + 7 * 2"

## What I learned

While making this project, I got more practice with:

- Python
- working with files in code
- debugging
- using AI tools in a program

## Notes

This was mainly a learning project, but it helped me understand how AI agents can do more than just answer questions.
