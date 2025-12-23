# 🎰 Israeli Lottery Analysis Project

A comprehensive statistical analysis tool for Israeli Lotto (לוטו) data using the innovative **SETs methodology**. This project combines AI-powered analysis with an interactive dashboard to provide insights into lottery patterns and probability calculations.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![CrewAI](https://img.shields.io/badge/CrewAI-1.4.1-green)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Environment Setup](#environment-setup)
- [Running the Project](#running-the-project)
- [Dashboard Features](#dashboard-features)
- [Data Files](#data-files)
- [The SETs Methodology](#the-sets-methodology)
- [Standalone EXE](#standalone-exe)

## 🎯 Overview

This project analyzes Israeli Lotto lottery data (6 numbers from 1-37) using a unique approach called **SETs** - predefined groups of numbers that statistically show patterns in lottery draws. The system includes:

- **AI-Powered Analysis**: Using CrewAI agents for intelligent statistical analysis
- **Interactive Dashboard**: Built with Streamlit for real-time data exploration
- **Probability Calculator**: Calculate winning odds using hypergeometric distribution
- **Historical Analysis**: Analyze 3,873+ lottery draws dating back to the lottery's inception

## ✨ Features

- 📊 **Overview Dashboard** - Key statistics, charts, and summary tables
- 🔄 **SET Comparison** - Visual comparison between all 16 SETs
- 🧮 **Probability Calculator** - Calculate theoretical vs. actual probabilities
- 📈 **Historical Trends** - Moving averages and time-series analysis
- 🔢 **Manual Lottery Checker** - Check any draw against all SETs
- 🎨 **SET Visual Grid** - Visual representation of SETs on a lottery form
- 💡 **Recommendations** - AI-generated insights and SET rankings

## 📁 Project Structure

```
project/
├── Data/
│   ├── lottery_dashboard.py      # Main Streamlit dashboard
│   ├── Lottery_Sets_Matches.csv  # Processed lottery data with SET matches
│   ├── Lottery_Sets_Matches.xlsx # Excel version of matches data
│   ├── SETS data.xlsx            # SET definitions (16 SETs)
│   ├── Lotto Results till 03-12-2025.xlsx  # Raw lottery results
│   ├── run_dashboard.py          # Dashboard launcher script
│   ├── run_dashboard.bat         # Windows batch launcher
│   └── dist/                     # Standalone EXE distribution
│       └── LotteryDashboard.exe
├── src/
│   └── project/
│       ├── main.py               # Main entry point with CrewAI flow
│       ├── crews/
│       │   └── poem_crew/
│       │       ├── lottery_crew.py    # CrewAI crew definition
│       │       └── config/
│       │           ├── agents.yaml    # AI agent configuration
│       │           └── tasks.yaml     # Analysis tasks definition
│       └── tools/
│           └── custom_tool.py    # Custom tools for agents
├── pyproject.toml                # Project dependencies
├── README.md                     # This file
└── .env                          # Environment variables (create this)
```

## 📋 Prerequisites

- **Python**: Version 3.10 - 3.13 (required)
- **Anaconda** (recommended) or standard Python installation
- **OpenAI API Key**: Required for AI-powered analysis features

### Required Python Packages

```
crewai[tools]==1.4.1
pandas>=2.0.0
openpyxl>=3.1.0
python-dotenv>=1.0.0
streamlit>=1.28.0
plotly>=5.18.0
numpy
```

## 🚀 Installation

### Option 1: Using UV (Recommended)

```bash
# Install UV if not already installed
pip install uv

# Navigate to project directory
cd project

# Install dependencies using CrewAI CLI
crewai install
```

### Option 2: Using pip

```bash
# Navigate to project directory
cd project

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install crewai[tools]==1.4.1 pandas openpyxl python-dotenv streamlit plotly numpy
```

### Option 3: Using Anaconda

```bash
# Create conda environment
conda create -n lottery python=3.11
conda activate lottery

# Install dependencies
pip install crewai[tools]==1.4.1 pandas openpyxl python-dotenv streamlit plotly numpy
```

## 🔐 Environment Setup

Create a `.env` file in the `project/` directory with the following content:

```env
# OpenAI API Configuration (Required for AI Analysis)
OPENAI_API_KEY=your_openai_api_key_here

# Optional: Specify OpenAI model (default: gpt-4)
OPENAI_MODEL_NAME=gpt-4

# Optional: For other LLM providers
# ANTHROPIC_API_KEY=your_anthropic_key
# GROQ_API_KEY=your_groq_key
```

### Getting an OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy and paste it into your `.env` file

> ⚠️ **Important**: Never commit your `.env` file to version control. It's already in `.gitignore`.

## ▶️ Running the Project

### Run Full Analysis + Dashboard

```bash
cd project
crewai run
```

Or using Python directly:
```bash
python -m project.main
```

### Run Dashboard Only (No AI Analysis)

```bash
cd project
crewai run dashboard
```

Or directly with Streamlit:
```bash
cd project/Data
streamlit run lottery_dashboard.py
```

### Run Analysis Without Dashboard

```bash
cd project
crewai run kickoff_no_dashboard
```

### Available Commands

| Command | Description |
|---------|-------------|
| `crewai run` | Run AI analysis + launch dashboard |
| `crewai run dashboard` | Launch dashboard only |
| `crewai run kickoff_no_dashboard` | Run AI analysis only |
| `crewai run plot` | Generate flow visualization |

## 🖥️ Dashboard Features

### 1. Overview
- Total draws analyzed
- Number of SETs
- Total 5-matches and 6-matches
- Statistical summary table
- Bar charts for match distribution

### 2. SET Comparison
- Side-by-side comparison of selected SETs
- Performance metrics visualization
- Theoretical vs actual probability comparison

### 3. Probability Calculator
- Standard lottery probability calculations
- SET-based probability improvements
- Tickets needed calculator for target win probability
- Cost estimation

### 4. Historical Trends
- Time-series analysis of SET performance
- Moving averages (10, 50, 100 draws)
- Trend visualization

### 5. Manual Lottery Checker
- Input any 6 lottery numbers
- Check matches against all 16 SETs
- Visual match distribution

### 6. SET Visual Grid
- Interactive visual representation
- See which numbers belong to each SET
- Lottery form layout

### 7. Recommendations
- SET rankings by performance score
- AI-generated insights
- Best SET suggestions based on historical data

## 📊 Data Files

| File | Description |
|------|-------------|
| `Lottery_Sets_Matches.csv` | Processed data showing match counts for each draw against all 16 SETs |
| `SETS data.xlsx` | Definition of all 16 SETs with their member numbers |
| `Lotto Results till 03-12-2025.xlsx` | Raw lottery draw results |
| `lottery_analysis.txt` | AI-generated analysis report |

## 🧮 The SETs Methodology

### What are SETs?

SETs are predefined groups of numbers from the lottery range (1-37). Instead of randomly selecting 6 numbers from all 37, you select from a smaller group (SET) of 13-16 numbers.

### Why Use SETs?

- **SET with 16 numbers**: P(5 matches) ≈ 3.95% (vs 0.008% standard)
- **SET with 16 numbers**: P(6 matches) ≈ 0.344% (vs 0.00004% standard)
- Improvement factor: ~500x for 5-matches, ~8,000x for 6-matches

### Probability Formula

Using hypergeometric distribution:
```
P(k) = C(N,k) × C(37-N, 6-k) / C(37,6)
```
Where:
- N = numbers in SET
- k = desired matches (5 or 6)
- C(n,r) = combination formula

## 📦 Standalone EXE

A standalone Windows executable is available in `Data/dist/`:

### Running the EXE

1. Navigate to `project/Data/dist/`
2. Ensure all data files are present:
   - `LotteryDashboard.exe`
   - `lottery_dashboard.py`
   - `Lottery_Sets_Matches.csv`
   - `Lottery_Sets_Matches.xlsx`
   - `SETS data.xlsx`
   - `Lotto Results till 03-12-2025.xlsx`
3. Double-click `LotteryDashboard.exe`
4. Dashboard will open in your default browser

> **Note**: Requires Python with Streamlit installed on the system (Anaconda recommended)

### Building the EXE

```bash
cd project/Data
pip install pyinstaller
pyinstaller --onefile --console --name "LotteryDashboard" run_dashboard.py
```

## 📄 License

This project is for educational and research purposes only. Lottery gambling involves risk - please play responsibly.

## 🙏 Acknowledgments

- [CrewAI](https://crewai.com) - AI agent framework
- [Streamlit](https://streamlit.io) - Dashboard framework
- [Plotly](https://plotly.com) - Interactive visualizations
- Israeli Lotto historical data

---

**⚠️ Disclaimer**: This tool is for statistical analysis and educational purposes only. Past lottery results do not guarantee future outcomes. The lottery is a game of chance - use this analysis responsibly.
