CONFIG = {
    "model_name": "resnet50_lstm",

    # Image Encoder
    "encoder": "resnet50",
    "encoder_pretrained": True,
    "encoder_frozen": True,

    # LSTM Decoder
    "embedding_dim": 512,
    "hidden_dim": 512,
    "lstm_layers": 1,
    "dropout": 0.3,

    # Hyperparameter Tuning
    "learning_rates": [
        0.001,
        0.0005,
        0.0001
    ],

    "batch_sizes": [
        16,
        32
    ],

    # Training
    "optimizer": "AdamW",
    "max_epochs": 15,
    "early_stopping_patience": 3,
    "loss": "CrossEntropyLoss",

    # Evaluation
    "primary_metric": "CIDEr"
}