from pathlib import Path
from functools import lru_cache
import gc
import torch
from PIL import Image
from transformers import BlipProcessor, BlipConfig, BlipForConditionalGeneration

#path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

CHECKPOINT_PATH = (
    PROJECT_ROOT
    / "checkpoints"
    / "blip_full_finetuning"
    / "best_model_repacked_v2.pth"
)

PROCESSOR_PATH = (
    PROJECT_ROOT
    / "outputs"
    / "blip_full_finetune"
    / "processor"
)

#config
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

NUM_BEAMS = 3
MAX_GENERATION_LENGTH = 81

#load BLIP full fine tune model
@lru_cache(maxsize=1)
def load_blip_model():

    if not CHECKPOINT_PATH.exists():
        raise FileNotFoundError(
            f"Checkpoint tidak ditemukan: {CHECKPOINT_PATH}"
        )

    if not PROCESSOR_PATH.exists():
        raise FileNotFoundError(
            f"Processor tidak ditemukan: {PROCESSOR_PATH}"
        )

    print("Loading BLIP processor...")

    processor = BlipProcessor.from_pretrained(
        str(PROCESSOR_PATH)
    )

    print("Loading checkpoint...")

    checkpoint = torch.load(
        CHECKPOINT_PATH,
        map_location="cpu",
        weights_only=False,
        mmap=True
    )

    model_name = checkpoint["config"]["MODEL_NAME"]

    print(f"Model architecture: {model_name}")
    print(f"Best epoch: {checkpoint['epoch']}")
    print(f"Best CIDEr: {checkpoint['best_cider']:.4f}")

    print("Loading BLIP configuration...")
    model_config = BlipConfig.from_pretrained(model_name)
    print("Initializing BLIP architecture...")
    model = BlipForConditionalGeneration(model_config)
    print("BLIP architecture initialized!")

    print("Loading fine-tuned weights...")

    model.load_state_dict(
        checkpoint["model_state_dict"],
        assign=True
    )
    print("Fine-tuned weights loaded successfully!")

    del checkpoint
    gc.collect()

    print("Moving model to device...")

    model.eval()
    model.to(DEVICE)

    print(f"Model successfully loaded on {DEVICE}")
    if torch.cuda.is_available():
        print(
            f"GPU memory allocated: "
            f"{torch.cuda.memory_allocated() / 1024**3:.2f} GB"
        )

    return processor, model, DEVICE

#image caption generator
def generate_caption(image, processor, model, device, sample=False):
    if not isinstance(image, Image.Image):
        raise TypeError("Input image must be a PIL Image.")

    image = image.convert("RGB")

    inputs = processor(images=image,return_tensors="pt")
    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    generation_config = {
        "max_length": 81,
        "repetition_penalty": 1.2,
    }

    if sample:
        generation_config.update({
            "do_sample": True,
            "top_p": 0.9,
            "top_k": 50,
            "temperature": 0.8,
            "num_return_sequences": 1,
        })
    else:
        generation_config.update({
            "do_sample": False,
            "num_beams": 3,
        })

    with torch.inference_mode():
        generated_ids = model.generate(
            **inputs,
            **generation_config
        )

    caption = processor.decode(
        generated_ids[0],
        skip_special_tokens=True
    )

    return caption.strip()