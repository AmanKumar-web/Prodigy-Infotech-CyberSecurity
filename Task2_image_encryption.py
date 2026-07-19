import os
from PIL import Image

def process_image(image_path, key):
    try:
        # Open the image
        img = Image.open(image_path)
        # Convert image to RGB mode to handle standard JPG/PNG uniformly
        img = img.convert("RGB")
        
        # Load pixel map
        pixels = img.load()
        width, height = img.size
        
        # Iterate through every single pixel in the image
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Perform XOR operation on each RGB channel using the secret key
                # Modulo 256 ensures the key stays within valid 8-bit color space bounds
                r_new = r ^ (key % 256)
                g_new = g ^ (key % 256)
                b_new = b ^ (key % 256)
                
                # Update the pixel map with the manipulated values
                pixels[x, y] = (r_new, g_new, b_new)
        
        return img
    except Exception as e:
        print(f"Error processing image: {e}")
        return None

def main():
    while True:
        print("\n" + "="*45)
        print("="*45)
        print("1. Encrypt / Decrypt an Image (XOR)")
        print("2. Exit Program")
        print("="*45)
        
        choice = input("Select an option (1-2): ").strip()
        
        if choice == '2':
            print("\nExiting program. Good luck with your Task-02 submission!")
            print("="*45)
            break
            
        if choice == '1':
            img_path = input("\nEnter the path to the image file (e.g., sample.jpg): ").strip()
            
            # Clean quotes if the user dragged and dropped the file into the terminal
            img_path = img_path.strip("'\"")
            
            if not os.path.exists(img_path):
                print("File not found! Please check the path and try again.")
                continue
                
            try:
                key = int(input("Enter an encryption/decryption key (integer): "))
            except ValueError:
                print("Error: Key must be an integer.")
                continue
                
            print("\nProcessing image pixels... Please wait...")
            processed_img = process_image(img_path, key)
            
            if processed_img:
                # Generate a dynamic output name
                dir_name, file_name = os.path.split(img_path)
                output_path = os.path.join(dir_name, "processed_" + file_name)
                
                # Save the manipulated image
                processed_img.save(output_path)
                print(f"\n Success! Output saved to: {output_path}")
                print("Note: Running the same file through with the SAME key will decrypt it.")
        else:
            print("\nInvalid choice! Please enter 1 or 2.")

if __name__ == "__main__":
    main()