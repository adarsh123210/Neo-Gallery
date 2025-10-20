# pip install diffusers transformers accelerate torch

from diffusers import DiffusionPipeline
import torch
import matplotlib.pyplot as plt # For displaying if needed
import os

# --- 1. Choose a Model ---
# This is a popular and relatively lightweight option.
# For more powerful models, see recommendations below.
model_id = "stabilityai/stable-diffusion-xl-base-1.0"
# model_id = "stabilityai/stable-diffusion-2-1" # Another good option

# --- 2. Load the Model Pipeline ---
print(f"Loading model: {model_id}...")
# Use 'fp16' for faster inference and less VRAM usage if your GPU supports it.
# Otherwise, remove `torch_dtype=torch.float16`
pipe = DiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16, # Use float16 for speed/VRAM if your GPU supports it
    use_safetensors=True # Recommended for security and faster loading
)

# Move the model to GPU if available
if torch.cuda.is_available():
    pipe.to("cuda")
    print("Model moved to GPU (CUDA).")
elif torch.backends.mps.is_available(): # For Apple Silicon Macs
    pipe.to("mps")
    print("Model moved to Apple Silicon (MPS).")
else:
    print("No GPU detected. Running on CPU (will be much slower).")

print("Model loaded successfully.")

# --- 3. Define your prompt ---
prompt = "A majestic astronaut riding a horse on Mars, highly detailed, photorealistic, cinematic lighting."
negative_prompt = "blurry, low quality, bad anatomy, deformed, ugly, cropped, text, watermark, out of frame" # What you DON'T want

# --- 4. Generate the image ---
print(f"\nGenerating image for prompt: '{prompt}'")

# Create appropriate generator based on available hardware
if torch.cuda.is_available():
    generator = torch.Generator("cuda").manual_seed(42)
elif torch.backends.mps.is_available():
    generator = torch.Generator().manual_seed(42)  # MPS doesn't support custom generators
else:
    generator = torch.Generator("cpu").manual_seed(42)

# Parameters for generation
image_generator = pipe(
    prompt=prompt,
    negative_prompt=negative_prompt,
    num_inference_steps=30,
    guidance_scale=7.5,
    generator=generator,
    num_images_per_prompt=1
).images[0] # The pipeline returns a list of images

# --- 5. Save/Display the image ---
output_dir = "generated_images"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "generated_image.png")
image_generator.save(output_path)
print(f"Image saved to {output_path}")

# Optional: Display the image
# plt.imshow(image_generator)
# plt.axis('off')
# plt.title("Generated Image")
# plt.show()