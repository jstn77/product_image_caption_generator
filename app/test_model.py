from pathlib import Path
from PIL import Image
from app.load.blip_full import (load_blip_model, generate_caption)

def main():
    print("INFERENCE TEST")
    print("=" * 50)

    #load fine-tuned model
    processor, model, device = load_blip_model()

    print(f"\nModel loaded on: {device}")

    #find a sample image from dataset
    project_root = Path(__file__).resolve().parents[1]
    image_dir = project_root / "data" / "images"

    supported_formats = {".jpg", ".jpeg", ".png", ".webp"}

    image_files = [
        path for path in image_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in supported_formats
    ]

    if not image_files:
        raise FileNotFoundError(
            f"Tidak ada gambar ditemukan di {image_dir}"
        )

    image_path = image_files[0]

    print(f"\nImage selected: {image_path.name}")

    #open image
    image = Image.open(image_path).convert("RGB")

    print("Generating caption...")
    #generate prediction
    caption = generate_caption(
        image=image,
        processor=processor,
        model=model,
        device=device
    )

    print("\n" + "=" * 50)
    print("INFERENCE RESULT")
    print("=" * 50)

    print(f"Image: {image_path.name}")
    print(f"Caption: {caption}")

    print("\nInference test successfully!")

if __name__ == "__main__":
    main()
