#!/usr/bin/env python
"""
Dashboard Launcher - Creates executable to run Streamlit Dashboard
"""
import subprocess
import sys
import os
import webbrowser
import time
import shutil
from pathlib import Path

def get_script_dir():
    """Get the directory where this script/exe is located"""
    if getattr(sys, 'frozen', False):
        # Running as compiled exe
        return Path(sys.executable).parent
    else:
        # Running as script
        return Path(__file__).parent

def find_python():
    """Find Python executable - prefer Anaconda which has all packages"""
    # Try Anaconda first (has all required packages)
    anaconda_paths = [
        r"C:\Users\user\anaconda3\python.exe",
        os.path.expanduser(r"~\anaconda3\python.exe"),
        os.path.expanduser(r"~\Anaconda3\python.exe"),
    ]
    
    for path in anaconda_paths:
        if os.path.exists(path):
            return path
    
    # Fallback to other Python installations
    common_paths = [
        r"C:\Python313\python.exe",
        r"C:\Python312\python.exe",
        r"C:\Python311\python.exe",
        r"C:\Python310\python.exe",
    ]
    
    for path in common_paths:
        if os.path.exists(path):
            return path
    
    # Last resort - use PATH
    python_path = shutil.which("python")
    if python_path:
        return python_path
    
    return None

def main():
    script_dir = get_script_dir()
    dashboard_path = script_dir / "lottery_dashboard.py"
    
    # Check if dashboard file exists
    if not dashboard_path.exists():
        print(f"Error: Dashboard file not found at {dashboard_path}")
        input("Press Enter to exit...")
        return
    
    print("=" * 50)
    print("  Lottery Analysis Dashboard Launcher")
    print("=" * 50)
    print(f"\nStarting dashboard from: {dashboard_path}")
    print("\nThe dashboard will open in your default browser.")
    print("To stop the server, close this window or press Ctrl+C")
    print("=" * 50)
    
    # Find Python executable
    if getattr(sys, 'frozen', False):
        # Running as EXE - need to find Python
        python_exe = find_python()
        if not python_exe:
            print("\nError: Python not found!")
            print("Please make sure Python is installed and in PATH.")
            input("\nPress Enter to exit...")
            return
        print(f"\nUsing Python: {python_exe}")
    else:
        # Running as script - use current Python
        python_exe = sys.executable
    
    # Open browser after a short delay
    url = "http://localhost:8501"
    
    def open_browser():
        time.sleep(6)  # Wait for server to start (increased delay)
        webbrowser.open(url)
    
    import threading
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.start()
    
    # Run streamlit
    try:
        os.chdir(script_dir)
        subprocess.run([
            python_exe, "-m", "streamlit", "run",
            str(dashboard_path),
            "--server.headless=true",
            "--browser.gatherUsageStats=false"
        ])
    except KeyboardInterrupt:
        print("\nShutting down dashboard...")
    except Exception as e:
        print(f"\nError running dashboard: {e}")
        print("\nMake sure you have Streamlit installed:")
        print("  pip install streamlit pandas plotly openpyxl")
        input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()

