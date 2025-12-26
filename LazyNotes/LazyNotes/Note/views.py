from django.shortcuts import render
from .models import Note
from django.http import JsonResponse
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import VideoUnavailable, TranscriptsDisabled, NoTranscriptFound
from transformers import pipeline
import re


summarizer = pipeline("summarization", model="t5-small")


def notes(request):
    if request.method == "POST":
        youtube_link = request.POST.get("YTlink", "").strip()
        print(youtube_link)

        if not youtube_link:
            return JsonResponse({"error": "No link provided"}, status=400)
        
        video_id_match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11}).*", youtube_link)
        if not video_id_match:
            return JsonResponse({"error": "Invalid YouTube URL"}, status=400)
        
        video_id = video_id_match.group(1)
        print(video_id)

        try:
            transcript = YouTubeTranscriptApi.get_transcript(video_id)
            transcript_text = " ".join([entry["text"] for entry in transcript])

            summary = summarize_text(transcript_text)
            print(summary)

            if request.user.is_authenticated:
                Note.objects.create(
                user=request.user,
                video_url=youtube_link,
                summary=summary
                )


            return render(request, "result.html", {"video_id": video_id, "summary": summary})


        except Exception as e:
            return render(request, "base.html", {"error": str(e)})


    

def summarize_text(text):
    chunk_size = 512  
    text_chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]

    summaries = []
    for chunk in text_chunks:
        input_length = len(chunk.split()) 
        max_length = max(50, input_length // 2) 

        try:
            summary = summarizer(chunk, max_length=max_length, min_length=30, do_sample=False)
            summaries.append(summary[0]["summary_text"])
        except Exception as e:
            print("Summarization error:", e)
            summaries.append(chunk)  

    return " ".join(summaries)
