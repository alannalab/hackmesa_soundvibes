import os

from src.segmentation import segment_video
from src.classification import classify_segments
from src.sound_mapping import map_sounds
from src.merge import merge_video_audio

def run_pipeline(video_path, segment_length=2.0):
    os.makedirs("segments", exist_ok=True)
    os.makedirs("audio", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    segments = segment_video(video_path, segment_length=segment_length)
    classifications = classify_segments(video_path, segments)
    audio_map = map_sounds(classifications)

    output_path = "output/final_result.mp4"
    merge_video_audio(video_path, segments, audio_map, output_path=output_path)

    return output_path
