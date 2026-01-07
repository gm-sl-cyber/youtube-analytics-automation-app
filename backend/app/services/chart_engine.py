import matplotlib.pyplot as plt
import os

# -------------------------
# CORE KPI CHART (unchanged)
# -------------------------
def generate_core_kpi_chart(prev, curr, path):
    labels = ["Views", "Watch Time", "Subscribers"]
    prev_values = [
        prev.get("kpis", {}).get("views", 0),
        prev.get("kpis", {}).get("watch_time", 0),
        prev.get("kpis", {}).get("subscribers", 0),
    ]
    curr_values = [
        curr.get("kpis", {}).get("views", 0),
        curr.get("kpis", {}).get("watch_time", 0),
        curr.get("kpis", {}).get("subscribers", 0),
    ]

    x = range(len(labels))

    plt.figure(figsize=(6, 4))
    plt.bar(x, prev_values, width=0.4, label=prev.get("month"), align="center")
    plt.bar(x, curr_values, width=0.4, label=curr.get("month"), align="edge")
    plt.xticks(x, labels)
    plt.legend()
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


# -------------------------
# AGE DISTRIBUTION PIE (FIXED)
# -------------------------
def generate_age_distribution_pie(audience: dict, path: str):
    labels = ["18–24", "25–34", "35–44", "45+"]
    values = [
        audience.get("age_18_24", 0),
        audience.get("age_25_34", 0),
        audience.get("age_35_44", 0),
        audience.get("age_45_plus", 0),
    ]

    # 🚨 CRITICAL FIX: prevent NaN pie
    total = sum(values)

    if total <= 0:
        # Create a placeholder image instead of crashing
        plt.figure(figsize=(4, 4))
        plt.text(
            0.5,
            0.5,
            "No audience data available",
            horizontalalignment="center",
            verticalalignment="center",
            fontsize=12
        )
        plt.axis("off")
        plt.tight_layout()
        plt.savefig(path)
        plt.close()
        return

    plt.figure(figsize=(4, 4))
    plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=140
    )
    plt.axis("equal")
    plt.tight_layout()
    plt.savefig(path)
    plt.close()
