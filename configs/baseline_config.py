CONFIG = {
    "model_name": "resnet50_lstm",

    "encoder": "resnet50",
    "encoder_pretrained": True,
    "encoder_frozen": True,
    "image_size": 224,

    "embedding_dim": 512,
    "hidden_dim": 512,
    "lstm_layers": 1,
    "dropout": 0.3,

    "learning_rates": [
        0.001,
        0.0005,
        0.0001
    ],

    "batch_sizes": [
        16,
        32
    ],

    "optimizer": "AdamW",
    "weight_decay": 0.01,
    "max_epochs": 15,
    "early_stopping_patience": 3,
    "loss": "CrossEntropyLoss",

    "primary_metric": "CIDEr",

    "seed": 42,
    "num_workers": 0,
    "device": "cuda",
}