import matplotlib.pyplot as plt
import seaborn as sns
import os

def burnout_chart(df):

    plt.figure(figsize=(10,5))

    plt.bar(
        df["Employee"],
        df["Burnout_Score"]
    )

    plt.title("Burnout Risk Score")
    plt.xlabel("Employee")
    plt.ylabel("Risk Score")
    plt.legend(["Burnout Score"], loc="upper left")

    # Get project root directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    visuals_dir = os.path.join(script_dir, "..", "visuals")
    
    plt.savefig(os.path.join(visuals_dir, "burnout_scores.png"), dpi=300, bbox_inches='tight')

    plt.close()


def correlation_heatmap(df):

    plt.figure(figsize=(8,6))

    sns.heatmap(
        df.select_dtypes(include='number').corr(),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Burnout Correlation Heatmap")

    # Get project root directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    visuals_dir = os.path.join(script_dir, "..", "visuals")
    
    plt.savefig(os.path.join(visuals_dir, "correlation_heatmap.png"), dpi=300, bbox_inches='tight')

    plt.close()