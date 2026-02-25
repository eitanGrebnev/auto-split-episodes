import requests


print('downloading....')

import requests

def download_video(url, output_path):
    response = requests.get(url, stream=True)
    response.raise_for_status()

    if response.status_code == 200:
        with open(output_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
    else:
        print("Error:", response.status_code)

# Example usage
video_url = "" # input url here.. 
output_file = "videeeo.mp4"

download_video(video_url, output_file)
