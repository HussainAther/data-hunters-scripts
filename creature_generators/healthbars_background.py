from PIL import Image, ImageDraw
import random

def create_ui_texture(filename="ui_bar_bg.png"):
    # 64x16 is a good size for a progress bar segment
    img = Image.new("RGBA", (64, 16), (20, 20, 25, 255)) # Dark navy background
    pixels = img.load()

    # Add digital "interference" (random dots)
    for _ in range(50):
        x, y = random.randint(0, 63), random.randint(0, 15)
        pixels[x, y] = (0, 242, 255, 50) # Very faint cyan

    # Add horizontal scanlines
    draw = ImageDraw.Draw(img)
    for y in range(0, 16, 2):
        draw.line((0, y, 64, y), fill=(0, 0, 0, 100))

    img.save(filename)
    print(f"UI Texture saved as {filename}")

if __name__ == "__main__":
    create_ui_texture()
