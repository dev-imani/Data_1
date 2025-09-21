import requests
import os
from dotenv import load_dotenv
import json

load_dotenv(dotenv_path=".env")

Channel_Handle = 'MrBeast'
API_Key = os.getenv("API_Key")

maxResults = 50


def getchannel_id():
    try:
        url = f'https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={Channel_Handle}&key={API_Key}'
        response = requests.get(url)
        data = response.json()

        json.dumps(data, indent=4)

        response.raise_for_status()
        channel_items = data['items'][0]
        channel_playlistId = channel_items['contentDetails']['relatedPlaylists']['uploads']
        print(channel_playlistId)

        return channel_playlistId
    except requests.exceptions.RequestException as e:
        raise e


def get_video_id(playlist_id):
    video_ids = []
    pageToken = None
    base_url = f'https://youtube.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults={maxResults}&playlistId={playlist_id}&key={API_Key}'
    try:
        while True:
            url = base_url

            if pageToken:
                url += f'&pageToken={pageToken}'

            response = requests.get(url)
            data = response.json()

            json.dumps(data, indent=4)

            response.raise_for_status()

            for item in data.get('items', []):
                video_id = item['contentDetails']['videoId']
                video_ids.append(video_id)
            pageToken = data.get('nextPageToken')
            if not pageToken:
                break

        return video_ids
    except requests.exceptions.RequestException as e:
        raise e


if __name__ == "__main__":
    playlist_id = getchannel_id()
    print(get_video_id(playlist_id))
