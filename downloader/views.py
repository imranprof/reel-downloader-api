from django.shortcuts import render
import subprocess
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(["POST"])
def download_media(request):
    url = request.data.get("url")
    if not url:
        return Response({"error": "URL is required"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # use yt-dlp to get direct downloadable link
        cmd = ["yt-dlp", "-g", url]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        video_url = result.stdout.strip()

        if not video_url:
            return Response({"error": "Failed to extract media"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response({"download_url": video_url})

    except subprocess.CalledProcessError as e:
        return Response({"error": e.stderr}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

