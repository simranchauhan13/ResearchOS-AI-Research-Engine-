# ResearchOS — AI Research Engine

An AI-powered research workspace that automates web research, content extraction, report generation, and critical evaluation using a multi-agent architecture.

## Overview

ResearchOS transforms a simple research query into a structured research report through an automated four-stage AI pipeline. It combines web search, web scraping, LLM-powered writing, and AI-based evaluation in a single interactive workspace.

## Key Features

- **Multi-Agent Research:** Uses specialized AI agents for web search and content extraction.
- **Web Search:** Retrieves relevant research information using Tavily.
- **Web Scraping:** Extracts readable content from relevant web pages using BeautifulSoup.
- **AI Report Generation:** Generates structured research reports with introductions, key findings, conclusions, and sources.
- **AI Critic:** Evaluates generated reports and provides scores, strengths, and improvement suggestions.
- **Interactive Dashboard:** Custom Streamlit interface with pipeline status visualization.
- **Session History:** Keeps completed research runs available during the application session.
- **Report Export:** Download generated research reports in Markdown format.

## Architecture

The application follows a four-stage sequential pipeline:

1. Search Agent — Finds relevant web information using Tavily.
2. Reader Agent — Extracts detailed content from selected URLs.
3. Writer Chain — Generates a structured research report using Groq.
4. Critic Chain — Evaluates the report and provides constructive feedback.

## Tech Stack

| Category               | Technologies            |
| ---------------------- | ----------------------- |
| Language               | Python                  |
| LLM Provider           | Groq                    |
| AI Framework           | LangChain               |
| Agent Orchestration    | LangGraph               |
| Web Search             | Tavily                  |
| Web Scraping           | BeautifulSoup, Requests |
| Frontend               | Streamlit               |
| Environment Management | Python dotenv           |

## Project Structure

```text
part_4/
│
├── app.py              # Streamlit application
├── Agents.py           # AI agents and LLM chains
├── pipeline.py         # Four-stage research pipeline
├── tools.py            # Web search and scraping tools
├── ui_components.py    # Reusable UI components
├── ui_styles.py        # Custom dashboard styling
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd folder_name
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain API keys from:

- [Groq Console](https://console.groq.com/)
- [Tavily](https://tavily.com/)

Never commit your `.env` file or expose API keys publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Workflow

**Input:** Enter a research topic.

**Processing:** The Search Agent and Reader Agent gather information, followed by the Writer and Critic chains.

**Output:** A structured research report, research sources, and AI-generated evaluation.

## Future Improvements

- Persistent research history.
- Parallel agent execution.
- Improved source verification and citation handling.
- Enhanced research quality evaluation.
- cloud integration.

---

**ResearchOS — Turning research questions into structured insights.**

<img width="1353" height="628" alt="Screenshot 2026-12-20 203552" src="https://github.com/user-attachments/assets/423d8b1d-e6e3-405c-a3fa-464d81672bcf" />
<img width="1334" height="609" alt="Screenshot 2026-12-20 203834" src="https://github.com/user-attachments/assets/473c70f8-b488-4f79-8e12-dfc414051c00" />
<img width="968" height="572" alt="Screenshot 2026-12-20 203608" src="https://github.com/user-attachments/assets/498583fb-7037-4e2f-baa9-7e740f8d22a6" />


