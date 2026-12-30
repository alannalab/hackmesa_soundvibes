import os
import requests

API_KEY_ELEVEN = os.environ["ELEVENLABS_API_KEY"]  # set in your environment, never in code

label_to_prompt = {
    "door_closing": "realistic wooden door closing sound",
    "birds_chirping": "light birds chirping in a quiet morning",
    "footsteps": "soft footsteps on pavement",
    "rain": "gentle rain falling",
    "none": "quiet room tone",
    "unknown": "quiet room tone"
}


def generate_sound(prompt, filename):
    url = "https://api.elevenlabs.io/v1/sound-generation"


    headers = {
        "xi-api-key": API_KEY_ELEVEN,
        "Content-Type": "application/json"
    }


    data = {
        "text": prompt,
        "duration_seconds": 2
    }


    print(f"Sending request for: {prompt}")
    response = requests.post(url, headers=headers, json=data)


    print("Status code:", response.status_code)


    if response.status_code != 200:
        print("Error generating sound:")
        print(response.text)
        return None


    with open(filename, "wb") as f:
        f.write(response.content)


    print(f"Saved file to {filename}")
    return filename




def map_sounds(classifications):
    os.makedirs("audio", exist_ok=True)


    if isinstance(classifications, dict):
        classifications = [classifications]


    audio_map = []


    for item in classifications:
        segment_id = item["segment_id"]
        label = item.get("sound_label", "unknown")


        prompt = label_to_prompt.get(label, "quiet room tone")


        safe_label = label.replace(" ", "_")
        audio_file = f"audio/{safe_label}_{segment_id}.mp3"


        print("Generating sound for:", segment_id)
        generated_file = generate_sound(prompt, audio_file)


        audio_map.append({
            "segment_id": segment_id,
            "audio_file": generated_file
        })


    return audio_map
