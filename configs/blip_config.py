CONFIG = {
    "model_name": "Salesforce/blip-image-captioning-base",

    "learning_rate": 2e-5,
    "weight_decay": 0.01,

    "batch_size": 2,
    "gradient_accumulation": 8,

    "max_epochs": 8,
    "early_stopping_patience": 2,

    "optimizer": "AdamW",
    "mixed_precision": True,

    "experiments": {
        "blip_frozen": {
            "freeze_vision_encoder": True
        },

        "blip_full_finetune": {
            "freeze_vision_encoder": False
        }
    }
}