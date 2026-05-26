import os
from data_loader import load_data
from burnout_calculator import calculate_burnout
from toxic_sprint_detector import detect_toxic_sprints
from dashboard import burnout_chart
from dashboard import correlation_heatmap

def main():

    github,jira,slack,meetings = load_data()

    burnout_df = calculate_burnout(
        github,
        jira,
        slack,
        meetings
    )

    print("\nBurnout Report\n")
    print(burnout_df)

    toxic = detect_toxic_sprints(burnout_df)

    print("\nToxic Sprint Employees\n")
    print(toxic)

    burnout_chart(burnout_df)

    correlation_heatmap(burnout_df)

    # Get project root directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    reports_dir = os.path.join(script_dir, "..", "reports")
    
    burnout_df.to_csv(
        os.path.join(reports_dir, "burnout_report.csv"),
        index=False
    )

    print("\nReports Generated Successfully")

if __name__ == "__main__":
    main()