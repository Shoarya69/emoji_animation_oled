from PIL import Image
import os



folder_path = "all"

 # list of GIFs, each GIF = list of frames (as arrays)
gif_file_paths = []  # corresponding list of file paths

for filename in sorted(os.listdir(folder_path)):
    if filename.lower().endswith('.gif') or filename.lower().endswith('.png') :
        filepath = os.path.join(folder_path, filename)
        gif_file_paths.append(filepath)
# Open the GIF

for fileName in gif_file_paths:

    gif = Image.open(fileName)
    is_gif = getattr(gif, "is_animated", False)
    print("Animated:", getattr(gif, "is_animated", False))
    print("Total frames:", getattr(gif, "n_frames", 1))

    # Desired width and height
    WIDTH, HEIGHT = 64, 64
    frames_resized = []
    # Loop through frames
    if is_gif:
        # Process GIF frames
        for frame_num in range(gif.n_frames):
            gif.seek(frame_num)
            frame = gif.convert('RGBA')
            frame_resized = frame.resize((WIDTH, HEIGHT), Image.LANCZOS)
            frames_resized.append(frame_resized)

        output_path = os.path.basename(fileName)
        frames_resized[0].save(
            f"out2/{output_path}",
            save_all=True,
            append_images=frames_resized[1:],
            loop=0,
            duration=gif.info.get('duration', 50)  # safe duration
        )

    else:
        # Process PNG (single frame)
        frame = gif.convert("RGBA")
        frame_resized = frame.resize((WIDTH, HEIGHT), Image.LANCZOS)

        # ---- FIX HERE: convert transparent → white ----
        background = Image.new("RGBA", frame_resized.size, (255, 255, 255, 255))
        background.paste(frame_resized, mask=frame_resized.split()[3])  # use alpha channel
        frame_final = background.convert("RGB")  # remove alpha

        output_path = os.path.basename(fileName)
        frame_final.save(f"out2/{output_path[:-3]}gif")  # save as PNG

    print(f"Saved resized file: {output_path}")