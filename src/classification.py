#classification
import os
import json
import re
import moviepy
from moviepy import VideoFileClip
from google import genai
from google.genai import types

API_KEY_GEMINI = os.environ["GEMINI_API_KEY"]  # set in your environment, never in code
client = genai.Client(api_key=API_KEY_GEMINI)

#classify segments
def classify_segments(video_path, segments):
    classified_segments = []


    print("Opening video...")
    video = VideoFileClip(video_path)


    for segment in segments:
        try:
            print(f"Processing segment {segment['segment_id']}...")


            # Extract clip WITHOUT reopening video
            clip = video.subclipped(segment["start"], segment["end"])


            clip_path = f"clip_{segment['start']}_{segment['end']}.mp4"
            clip.write_videofile(
                clip_path,
                codec="libx264",
                audio_codec="aac",
                logger=None
            )


            # Call Gemini
            response = classify_w_gemini(clip_path)


            classified_segments.append({
                "segment_id": segment["segment_id"],
                "mood": response.get("mood", "unknown"),
                "summary": response.get("summary", "N/A"),
                "sound_label": response.get("sound_label", "unknown")
            })


        except Exception as e:
            print(f"Error in segment {segment['segment_id']}: {e}")


            classified_segments.append({
                "segment_id": segment["segment_id"],
                "mood": "error",
                "summary": "processing failed",
                "sound_label": "error"
            })


    video.close()
    return classified_segments


#CLASSIFY EACH SEGMENT WITH GEMINI
def classify_w_gemini(clip_path):
    prompt = """
Analyze this short video clip.


Return STRICT JSON ONLY:
{
  "mood": "<one word>",
  "summary": "<max 15 words>",
  "sound_label": "<snake_case>"
}
"""


    try:
        with open(clip_path, "rb") as f:
            video_bytes = f.read()


        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=[
                types.Part.from_bytes(
                    data=video_bytes,
                    mime_type="video/mp4"
                ),
                prompt
            ]
        )


        print("Gemini raw response:", response.text)
        return parse_json_response(response.text)


    except Exception as e:
        print("Gemini error:", repr(e))
        return {
            "mood": "unknown",
            "summary": f"gemini error: {e}",
            "sound_label": "unknown"
        }




#parse json
def parse_json_response(text):
    try:
        return json.loads(text)


    except:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                pass


    return {
        "mood": "unknown",
        "summary": "could not parse",
        "sound_label": "unknown"
    }




#implement the results
# if __name__ == "__main__":
#     print("Starting pipeline...")


#     # segments = [
#     #     {"segment_id": 1, "start": 0, "end": 2},
#     #     {"segment_id": 2, "start": 2, "end": 4}
#     # ]


#     result = classify_segments("sample_video.mp4", segments)


#     print("\nFINAL RESULT:")
#     print(json.dumps(result, indent=2))
