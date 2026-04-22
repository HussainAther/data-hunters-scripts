from PIL import Image

def create_particle_spark(filename="spark.png"):
    img = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
    pixels = img.load()
    
    # Simple cross shape
    for i in range(8):
        pixels[i, 4] = (255, 255, 255, 255)
        pixels[4, i] = (255, 255, 255, 255)
        
    img.save(filename)
    print(f"Particle Spark saved as {filename}")

if __name__ == "__main__":
    create_particle_spark()
