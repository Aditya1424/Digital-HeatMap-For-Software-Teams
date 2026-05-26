import pandas as pd
import os

def load_data():
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Navigate to project root and then to data folder
    data_dir = os.path.join(script_dir, "..", "data")
    
    github = pd.read_csv(os.path.join(data_dir, "github_activity.csv"))
    jira = pd.read_csv(os.path.join(data_dir, "jira_tickets.csv"))
    slack = pd.read_csv(os.path.join(data_dir, "slack_activity.csv"))
    meetings = pd.read_csv(os.path.join(data_dir, "meetings.csv"))

    return github, jira, slack, meetings