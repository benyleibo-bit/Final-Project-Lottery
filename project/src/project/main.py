#!/usr/bin/env python
import os
import subprocess
import sys
import webbrowser
import time
from pathlib import Path

import pandas as pd
from pydantic import BaseModel
from dotenv import load_dotenv

from crewai.flow import Flow, listen, start

from project.crews.poem_crew.lottery_crew import LotteryCrew


# Load environment variables
load_dotenv()

# Path to Data folder
# main.py is at: project/src/project/main.py
# Data is at: project/Data
DATA_PATH = Path(__file__).parent.parent.parent / "Data"


def launch_dashboard():
    """Launch the Streamlit dashboard"""
    dashboard_path = DATA_PATH / "lottery_dashboard.py"
    
    if not dashboard_path.exists():
        print(f"Dashboard not found at: {dashboard_path}")
        return None
    
    print("\n" + "="*50)
    print("🚀 Launching Lottery Analysis Dashboard...")
    print("="*50)
    
    # Launch streamlit in a subprocess
    process = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", str(dashboard_path), 
         "--server.headless", "true"],
        cwd=str(DATA_PATH),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    # Wait a moment for streamlit to start
    time.sleep(3)
    
    # Open browser
    url = "http://localhost:8501"
    print(f"📊 Dashboard running at: {url}")
    print("Press Ctrl+C to stop the dashboard")
    
    try:
        webbrowser.open(url)
    except:
        print(f"Please open {url} in your browser manually")
    
    return process


def load_analysis_summary():
    """Load the analysis results and create a summary for the agent"""
    # Load the matches CSV
    matches_file = DATA_PATH / "Lottery_Sets_Matches.csv"
    df = pd.read_csv(matches_file)
    
    # Get SET columns
    set_cols = [col for col in df.columns if col.startswith('SET')]
    
    # Create summary statistics
    summary = []
    summary.append(f"=== LOTTERY ANALYSIS SUMMARY ===")
    summary.append(f"Total draws analyzed: {len(df)}")
    summary.append(f"Number of SETs: {len(set_cols)}")
    
    summary.append(f"\n=== STATISTICS PER SET ===")
    for col in set_cols:
        count_5 = len(df[df[col] == 5])
        count_6 = len(df[df[col] == 6])
        mean = df[col].mean()
        summary.append(f"{col}: Mean={mean:.2f}, 5-matches={count_5}, 6-matches={count_6}")
    
    summary.append(f"\n=== LAST 20 DRAWS ===")
    recent = df.head(20)[['Lottery_No', 'Date', 'Numbers'] + set_cols]
    summary.append(recent.to_string(index=False))
    
    summary.append(f"\n=== DRAWS WITH 6 MATCHES ===")
    for col in set_cols:
        perfect = df[df[col] == 6]
        if len(perfect) > 0:
            summary.append(f"\n{col} ({len(perfect)} draws):")
            for _, row in perfect.iterrows():
                summary.append(f"  Draw {row['Lottery_No']}: {row['Numbers']}")
    
    return "\n".join(summary)


def load_sets_info():
    """Load SETS data and format it"""
    sets_file = DATA_PATH / "SETS data.xlsx"
    df = pd.read_excel(sets_file)
    
    summary = ["=== SETS DEFINITION ==="]
    for idx, row in df.iterrows():
        set_name = row['SET Name']
        if pd.isna(set_name):
            continue
        numbers = []
        for col in df.columns[1:-1]:
            val = row[col]
            if pd.notna(val):
                try:
                    numbers.append(int(val))
                except:
                    pass
        if numbers:
            summary.append(f"{set_name}: {sorted(numbers)}")
    
    return "\n".join(summary)


class LotteryState(BaseModel):
    lottery_results: str = ""
    sets_data: str = ""
    analysis: str = ""

    class Config:
        arbitrary_types_allowed = True


class LotteryFlow(Flow[LotteryState]):

    @start()
    def get_lottery_data(self, crewai_trigger_payload: dict = None):
        print("Loading lottery data...")

        # Use trigger payload if available
        if crewai_trigger_payload:
            self.state.lottery_results = crewai_trigger_payload.get('lottery_results', '')
            self.state.sets_data = crewai_trigger_payload.get('sets_data', '')
            print(f"Using trigger payload")
        else:
            # Load summarized analysis data (not raw data - too large for LLM)
            self.state.lottery_results = load_analysis_summary()
            self.state.sets_data = load_sets_info()
            
        print("Data loaded successfully")
        print(f"Analysis summary length: {len(self.state.lottery_results)} chars")
        print(f"Sets info length: {len(self.state.sets_data)} chars")

    @listen(get_lottery_data)
    def analyze_lottery(self):
        print("Analyzing lottery")
        result = (
            LotteryCrew()
            .crew()
            .kickoff(inputs={
                "lottery_results": self.state.lottery_results,
                "sets_data": self.state.sets_data
            })
        )

        print("Analysis completed successfully")
        self.state.analysis = result.raw

    @listen(analyze_lottery)
    def save_analysis(self):
        print("Saving analysis")
        output_path = DATA_PATH / "lottery_analysis.txt"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(self.state.analysis)
        print(f"Analysis saved to: {output_path}")


def kickoff(with_dashboard: bool = True):
    """Run the lottery analysis flow and optionally launch dashboard"""
    lottery_flow = LotteryFlow()
    lottery_flow.kickoff()
    
    if with_dashboard:
        dashboard_process = launch_dashboard()
        if dashboard_process:
            try:
                # Keep running until user interrupts
                dashboard_process.wait()
            except KeyboardInterrupt:
                print("\n\n🛑 Stopping dashboard...")
                dashboard_process.terminate()
                print("Dashboard stopped.")


def kickoff_no_dashboard():
    """Run the lottery analysis flow without dashboard"""
    kickoff(with_dashboard=False)


def dashboard_only():
    """Launch only the dashboard without running analysis"""
    print("🚀 Starting Dashboard Only Mode...")
    dashboard_process = launch_dashboard()
    if dashboard_process:
        try:
            dashboard_process.wait()
        except KeyboardInterrupt:
            print("\n\n🛑 Stopping dashboard...")
            dashboard_process.terminate()
            print("Dashboard stopped.")


def plot():
    lottery_flow = LotteryFlow()
    lottery_flow.plot()


def run_with_trigger():
    """
    Run the flow with trigger payload.
    """
    import json
    import sys

    # Get trigger payload from command line argument
    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    # Create flow and kickoff with trigger payload
    # The @start() methods will automatically receive crewai_trigger_payload parameter
    lottery_flow = LotteryFlow()

    try:
        result = lottery_flow.kickoff({"crewai_trigger_payload": trigger_payload})
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the flow with trigger: {e}")


if __name__ == "__main__":
    kickoff()
