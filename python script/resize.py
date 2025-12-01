from PIL import Image
import os



folder_path = "/home/shoarya/Desktop/Ardino_project/all_emoji"

 # list of GIFs, each GIF = list of frames (as arrays)
gif_file_paths = []  # corresponding list of file paths

for filename in sorted(os.listdir(folder_path)):
    if filename.lower().endswith('.gif'):
        filepath = os.path.join(folder_path, filename)
        gif_file_paths.append(filepath)
# Open the GIF

for fileName in gif_file_paths:

    gif = Image.open(fileName)

    print("Animated:", getattr(gif, "is_animated", False))
    print("Total frames:", getattr(gif, "n_frames", 1))

    # Desired width and height
    WIDTH, HEIGHT = 64, 64

    # Loop through frames
    frames_resized = []

    for frame_num in range(gif.n_frames):
        gif.seek(frame_num)             # Go to frame
        frame = gif.convert('RGBA')     # Convert to RGBA for manipulation
        frame_resized = frame.resize((WIDTH, HEIGHT), Image.LANCZOS)
        frames_resized.append(frame_resized)

    output_path = os.path.basename(fileName)    
    # Optional: save resized frames as new GIF
    frames_resized[0].save(f"out/{output_path}", save_all=True, append_images=frames_resized[1:], loop=0, duration=gif.info['duration'])
    print(f"Saved resized GIF to: {output_path}")