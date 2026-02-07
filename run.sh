#!/usr/bin/env bash
# Run main.py using LLM_Basics venv (has langchain + langchain-openai)
cd "$(dirname "$0")"
exec ../../.venv/bin/python main.py "$@"
