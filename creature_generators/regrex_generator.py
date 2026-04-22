from PIL import Image

def create_pixel_regrex(filename="regrex_pixel.png"):
    # Create a 16x16 image with a transparent background
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    pixels = img.load()

    # Define the "Data Snake" body coordinates (x, y)
    # A winding path from bottom to top
    body_points = [
        (4,14), (5,14), (6,13), (7,12), (8,12), (9,13), 
        (10,14), (11,14), (12,13), (11,11), (10,10), 
        (9,9), (8,9), (7,8), (6,7), (5,6), (4,5), 
        (5,4), (6,3), (7,3), (8,4)
    ]

    # Colors
    core_color = (255, 255, 255, 255)    # White center
    glow_color = (0, 242, 255, 180)     # Neon Cyan outer

    # Draw the glow (thicker)
    for x, y in body_points:
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if 0 <= x+dx < 16 and 0 <= y+dy < 16:
                    pixels[x+dx, y+dy] = glow_color

    # Draw the white core
    for x, y in body_points:
        pixels[x, y] = core_color
        
    # Draw the "Eyes"
    pixels[7, 2] = (255, 50, 50, 255) # Red eyes for contrast
    pixels[9, 2] = (255, 50, 50, 255)

    # Save it!
    img.save(filename)
    print(f"Pixel Regrex saved as {filename}")

if __name__ == "__main__":
    create_pixel_regrex()
