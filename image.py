from diffusers import DiffusionPipeline
import torch
import os

model_id = "stabilityai/stable-diffusion-xl-base-1.0"

print(f"Loading model: {model_id}...")

pipe = DiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16,
    use_safetensors=True
)

# Move to GPU
if torch.cuda.is_available():
    pipe.to("cuda")
    print("Model moved to GPU (CUDA).")
else:
    print("Running on CPU.")

# ✅ MEMORY OPTIMIZATIONS (VERY IMPORTANT)
pipe.enable_model_cpu_offload()
pipe.enable_attention_slicing()

# Optional (if installed)
# pipe.enable_xformers_memory_efficient_attention()

print("Model loaded successfully.")

prompt="lego batman, cinematic lighting, detailed, high quality, 4k, realistic, dynamic pose, dramatic background"
negative_prompt = "blurry, low quality, bad anatomy, deformed, ugly, cropped, text, watermark, out of frame"

print(f"\nGenerating image...")

# Generator
generator = torch.Generator("cuda").manual_seed(42)

# Clear VRAM
torch.cuda.empty_cache()


# ✅ SAFE SETTINGS FOR 6GB GPU
image = pipe(
    prompt=prompt,
    negative_prompt=negative_prompt,
    height=512,              # 🔻 reduced from 1024
    width=512,               # 🔻 reduced from 1024
    num_inference_steps=20,  # 🔻 reduced
    guidance_scale=7.0,
    generator=generator
).images[0]

# Save
output_dir = "generated_images"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "generated_image.png")
image.save(output_path)

print(f"Image saved to {output_path}")