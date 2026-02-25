import os
import moviepy.editor
from moviepy.video.io.ffmpeg_tools import ffmpeg_extract_subclip


print('started')


def split_mp4(file_path, output_folder, segment_length, skip_time):
    video = moviepy.editor.VideoFileClip(file_path)
    duration = video.duration

    start_time = skip_time
    end_time = start_time + segment_length

    segment_count = 1
    while start_time < duration:
        output_file = os.path.join(output_folder, f"segment_{segment_count}.mp4")
        ffmpeg_extract_subclip(file_path, start_time, end_time, targetname=output_file)

        segment_count += 1
        start_time = end_time
        end_time += segment_length

        if end_time > duration:
            end_time = duration

# Set the input and output file paths
input_folder = r"" #input path here.. 
input_file = os.path.join(input_folder, "hotdog.mp4")
output_folder = os.path.join(input_folder, "hotdog_clips")

# Create the output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Split the MP4 file
split_mp4(input_file, output_folder, segment_length=50, skip_time=30)

print('finished')
