from PIL import Image
import random

def create_outlair_sprite(filename="outlair_pixel.png"):
    # Create a 32x32 transparent canvas
    img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    pixels = img.load()

    # Define a 'baseline' cluster (the normal data)
    for _ in range(40):
        x = random.randint(12, 20)
        y = random.randint(12, 20)
        pixels[x, y] = (255, 165, 0, 180) # Orange glow

    # Define the 'Outliers' (the dangerous spikes)
    # These are far away from the center
    spikes = [(4, 4), (28, 5), (5, 27), (26, 26)]
    for sx, sy in spikes:
        # Drawing a small 2x2 block for each outlier spike
        for dx in range(2):
            for dy in range(2):
                pixels[sx+dx, sy+dy] = (255, 50, 50, 255) # Sharp Red

    img.save(filename)
    print(f"Outlair Sprite saved as {filename}")

if __name__ == "__main__":
    create_outlair_sprite()
