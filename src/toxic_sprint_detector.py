def detect_toxic_sprints(df):

    toxic_employees = df[
        (df["Weekend_Commits"] > 15) &
        (df["Meeting_Hours_Per_Week"] > 15)
    ]

    return toxic_employees