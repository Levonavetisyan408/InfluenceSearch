import os
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


class Search:
    def __init__(self):
        self.DEVELOPER_KEY = os.getenv("YOUTUBE_API_KEY")
        self.YOUTUBE_API_SERVICE_NAME = "youtube"
        self.YOUTUBE_API_VERSION = "v3"

    def Youtube(self, keyword, min_subscribers, max_subscribers, max_pages):
        youtube = build(
            self.YOUTUBE_API_SERVICE_NAME,
            self.YOUTUBE_API_VERSION,
            developerKey=self.DEVELOPER_KEY,
        )

        next_page_token = None
        subscriber_counts = {}
        channel_icons = {}
        custom_urls = {}
        channel_videos = {}

        try:
            for i in range(max_pages):
                search_response = youtube.search().list(
                    q=keyword,
                    type="video",
                    part="id,snippet",
                    maxResults=50,
                    regionCode="US",
                    pageToken=next_page_token,
                ).execute()

                video_ids = [
                    item["id"]["videoId"] for item in search_response["items"]
                ]
                channel_ids = [
                    item["snippet"]["channelId"] for item in search_response["items"]
                ]

                if not video_ids or not channel_ids:
                    break

                channel_response = youtube.channels().list(
                    part="snippet,statistics",
                    id=",".join(channel_ids),
                    maxResults=50,
                ).execute()

                for channel in channel_response["items"]:
                    channel_id = channel["id"]
                    subscriber_counts[channel_id] = int(
                        channel["statistics"].get("subscriberCount", 0)
                    )
                    channel_icons[channel_id] = channel["snippet"]["thumbnails"][
                        "default"
                    ]["url"]
                    custom_urls[channel_id] = channel["snippet"].get("customUrl")

                video_response = youtube.videos().list(
                    part="snippet,statistics",
                    id=",".join(video_ids),
                    maxResults=50,
                ).execute()

                for video in video_response["items"]:
                    channel_id = video["snippet"]["channelId"]

                    if channel_id not in subscriber_counts:
                        continue

                    if min_subscribers <= subscriber_counts[channel_id] <= max_subscribers:
                        if channel_id not in channel_videos:
                            channel_videos[channel_id] = {
                                "channel_title": video["snippet"]["channelTitle"],
                                "subscriber_count": subscriber_counts[channel_id],
                                "channel_icon": channel_icons[channel_id],
                                "custom_url": custom_urls[channel_id],
                                "videos": [],
                            }

                        channel_videos[channel_id]["videos"].append(
                            {
                                "video_title": video["snippet"]["title"],
                                "video_id": video["id"],
                            }
                        )

                next_page_token = search_response.get("nextPageToken")
                if not next_page_token:
                    break

        except HttpError as error:
            if error.resp.status == 403 and "quota" in str(error).lower():
                print("YouTube API quota exceeded.")
                return None
            raise

        return channel_videos