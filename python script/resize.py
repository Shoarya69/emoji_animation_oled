from PIL import Image

# Open the GIF
fileName = "/home/shoarya/Downloads/sad.gif"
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

# Optional: save resized frames as new GIF
frames_resized[0].save("resized_animation.gif", save_all=True, append_images=frames_resized[1:], loop=0, duration=gif.info['duration'])
