CONFIG = {
    "model_name": "Salesforce/blip-image-captioning-base",

    #dataset columns
    "image_column": "image_path",
    "caption_column": "caption",

    #training hyperparameters
    "learning_rate": 2e-5,
    "weight_decay": 0.01,
    "batch_size": 1,
    "gradient_accumulation": 16,

    #training duration
    "max_epochs": 8,
    "early_stopping_patience": 2,

    #optimization
    "optimizer": "AdamW",
    "mixed_precision": True,
    "precision": "fp16",
    "max_grad_norm": 1.0,

    "max_target_length": 128,

    "num_workers": 0,
    "pin_memory": False,

    "seed": 42,

    "validation_generation_samples": 200,

    "image_column": "image_path",
    "caption_column": "caption",

    "save_dir": "outputs/blip_frozen_vision",

    "experiments": {
        "blip_frozen": {
            "freeze_vision_encoder": True
        },

        "blip_full_finetune": {
            "freeze_vision_encoder": False
        }
    }
}
