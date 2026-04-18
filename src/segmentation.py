import os
import math
from moviepy import VideoFileClip

#segmentation
def segment_video(video_path, segment_length=2.0, output_dir="segments"):
    if os.path.exists(output_dir) and not os.path.isdir(output_dir):
        raise ValueError(f"{output_dir} exists but is not a directory")

    os.makedirs(output_dir, exist_ok=True)

    video = VideoFileClip(video_path)
    duration = video.duration
    print("Raw video duration:", duration)

    # If duration is basically an exact multiple, round it down cleanly
    ratio = duration / segment_length
    if abs(ratio - round(ratio)) < 1e-3:
        n_segments = int(round(ratio))
    else:
        n_segments = math.ceil(ratio)

    segments = []

    for segment_id in range(n_segments):
        start = segment_id * segment_length
        end = min(start + segment_length, duration)

        # Skip microscopic leftover tails
        if end - start < 0.25:
            break

        segment_file = os.path.join(output_dir, f"seg_{segment_id}.mp4")
        print(f"Creating segment {segment_id}: {start:.3f}s to {end:.3f}s")

        clip = video.subclipped(start, end).without_audio()
        clip.write_videofile(
            segment_file,
            codec="libx264",
            audio=False,
            fps=video.fps
        )
        clip.close()

        segments.append({
            "segment_id": segment_id,
            "start": round(start, 3),
            "end": round(end, 3),
            "file": segment_file
        })

    video.close()
    return segments


if __name__ == "__main__":
    segments = segment_video("sample_video.mp4", segment_length=2.0)
    print("\nFinal segment metadata:")
    for seg in segments:
        print(seg)
