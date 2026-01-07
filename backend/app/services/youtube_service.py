from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os

# Get token info from database or environment
def get_youtube_service(access_token):
    creds = Credentials(token=access_token)
    service = build('youtubeAnalytics', 'v2', credentials=creds)
    return service

def fetch_channel_analytics(service, channel_id, start_date, end_date):
    response = service.reports().query(
        ids=f'channel=={channel_id}',
        startDate=start_date,
        endDate=end_date,
        metrics='views,estimatedMinutesWatched,subscribersGained,averageViewDuration,impressionClickThroughRate,impressions',
        dimensions='day',
        sort='day'
    ).execute()
    
    # Process response to sum up monthly metrics
    result = {
        "views": sum([int(r[0]) for r in response.get('rows', [])]),
        "watchTime": sum([int(r[1]) for r in response.get('rows', [])]),
        "subscribers": sum([int(r[2]) for r in response.get('rows', [])]),
        "avgViewDuration": sum([float(r[3]) for r in response.get('rows', [])])/len(response.get('rows', [])) if response.get('rows') else 0,
        "ctr": sum([float(r[4]) for r in response.get('rows', [])])/len(response.get('rows', [])) if response.get('rows') else 0,
        "impressions": sum([int(r[5]) for r in response.get('rows', [])]),
    }
    return result
