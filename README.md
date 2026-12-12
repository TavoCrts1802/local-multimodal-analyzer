# Local Multimodal Image Analyzer (LLaVA + LangChain)

A privacy-first, offline command-line application that analyzes local images and answers user questions using an open-source Vision-Language Model (**LLaVA**) running locally via **Ollama** and **LangChain**.

## Problem Solved
Cloud-based multimodal APIs require sending images to external servers, depend on an internet connection, and incur per-token costs. This project solves those limitations by running visual reasoning **100% locally**, ensuring full data privacy and zero API costs.

## Features
- **100% Local & Private:** Powered by `llava` via `langchain-ollama`—no API keys or internet required after model download.
- **Interactive Multi-Question Loop:** Load an image once and ask multiple follow-up questions before switching images (`change`) or exiting (`exit`).
- **Path Validation & Clean UX:** Supports both relative filenames and full Windows paths (automatically stripping quotes) with file-existence checks.
- **Clean Python Standards:** Structured with modular functions, docstrings, and PEP 8 formatting.

## Tech Stack
- Python 3
- LangChain (`langchain-core`, `langchain-ollama`)
- Ollama (`llava` Vision-Language Model)
- Standard Library (`base64`, `os`)

## Prerequisites
1. Install [Ollama](https://ollama.com).
2. Pull the local multimodal model:
   ```bash
   ollama pull llava
   ```

## How to Run
1. Clone this repository and enter the project folder.
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Run the analyzer:
   ```powershell
   python image_analyzer.py
   ```

## What I Learned
- Trade-offs between cloud-based and local LLM deployments (privacy, offline capability, and hardware constraints).
- Encoding binary image files into **Base64** strings to pass visual inputs inside LangChain `HumanMessage` objects.
- Running open-source multimodal models locally using **Ollama** and `ChatOllama`.
- Designing cleaner Python CLI workflows with nested loops, input validation, docstrings, and PEP 8 conventions.