from PIL import Image

def create_clusteron_sprite(filename="clusteron_pixel.png"):
    img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    pixels = img.load()

    # Colors for the different clusters
    colors = [
        (0, 255, 150, 255), # Mint Green
        (0, 200, 255, 255), # Sky Blue
        (180, 100, 255, 255) # Purple
    ]

    # Draw three distinct 'centroids'
    centroids = [(10, 10), (22, 12), (16, 22)]
    
    for i, (cx, cy) in enumerate(centroids):
        current_color = colors[i]
        # Create a small pixel cluster for each centroid
        for dx in range(-2, 3):
            for dy in range(-2, 3):
                if abs(dx) + abs(dy) <= 3: # Diamond shape cluster
                    x, y = cx + dx, cy + dy
                    if 0 <= x < 32 and 0 <= y < 32:
                        # Core is brighter, edges are slightly transparent
                        alpha = 255 if abs(dx) + abs(dy) < 2 else 160
                        pixels[x, y] = (current_color[0], current_color[1], current_color[2], alpha)

    img.save(filename)
    print(f"Clusteron Sprite saved as {filename}")

if __name__ == "__main__":
    create_clusteron_sprite()
