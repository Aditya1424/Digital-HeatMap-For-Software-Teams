import pandas as pd
import numpy as np

def calculate_burnout(github, jira, slack, meetings):

    df = github.merge(jira,on="Employee")
    df = df.merge(slack,on="Employee")
    df = df.merge(meetings,on="Employee")

    df["Burnout_Score"] = (
            df["Weekend_Commits"]*0.30 +
            df["Messages_After_Hours"]*0.20 +
            df["Open_Tickets"]*0.25 +
            df["Meeting_Hours_Per_Week"]*0.25
    )

    df["Risk_Level"] = np.where(
        df["Burnout_Score"] > 50,
        "High",
        np.where(df["Burnout_Score"] > 30,"Medium","Low")
    )

    return df