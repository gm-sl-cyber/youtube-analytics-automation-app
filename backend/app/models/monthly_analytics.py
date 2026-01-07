from datetime import datetime


def build_monthly_doc(
    channel_id: str,
    month: str,
    kpis: dict,
    content_output: dict,
    community: dict,
    traffic_sources: dict,
    audience: dict,
    revenue: dict,
    playlists: list
):
    """
    Builds ONE monthly analytics document.
    This structure MUST match MongoDB schema exactly.
    """

    return {
        "channel_id": channel_id,
        "month": month,  # "2024-12"

        "kpis": {
            "views": int(kpis["views"]),
            "watch_time": int(kpis["watch_time"]),
            "subscribers": int(kpis["subscribers"]),
            "ctr": float(kpis["ctr"]),
        },

        "content_output": {
            "long_videos": int(content_output["long_videos"]),
            "shorts": int(content_output["shorts"]),
            "shorts_views": int(content_output["shorts_views"]),
            "shorts_subscribers": int(content_output["shorts_subscribers"]),
        },

        "community": {
            "posts": int(community["posts"]),
            "likes": int(community["likes"]),
            "comments": int(community["comments"]),
        },

        "traffic_sources": {
            "browse": int(traffic_sources["browse"]),
            "suggested": int(traffic_sources["suggested"]),
            "search": int(traffic_sources["search"]),
            "external": int(traffic_sources["external"]),
        },

        "audience": {
            "age_18_24": int(audience["age_18_24"]),
            "age_25_34": int(audience["age_25_34"]),
            "age_35_44": int(audience["age_35_44"]),
            "age_45_plus": int(audience["age_45_plus"]),
            "subscriber_watch_time_pct": int(audience["subscriber_watch_time_pct"]),
        },

        "revenue": {
            "ads": float(revenue["ads"]),
            "memberships": float(revenue["memberships"]),
            "super_chat": float(revenue["super_chat"]),
        },

        "playlists": [
            {
                "name": p["name"],
                "views": int(p["views"]),
            }
            for p in playlists
        ],

        "created_at": datetime.utcnow(),
    }
