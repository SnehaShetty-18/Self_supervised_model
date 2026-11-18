ml-engine/
│
├── data/
│   ├── raw/                     # Downloaded satellite scenes
│   │   ├── sentinel/            # Sentinel-2 imagery
│   │   └── landsat/             # Landsat imagery
│   │
│   ├── tiles/                   # Tiles for training
│   │   ├── train/               # Training tiles
│   │   └── val/                 # Validation tiles
│   │
│   └── region_data/             # Processed regional data
│
├── preprocessing/
│   ├── download_sentinel.py     # Download satellite images
│   ├── cloud_filter.py          # Remove cloudy images
│   ├── tile_generator.py        # Generate training tiles
│   └── normalize.py             # Pixel normalization
│
├── models/
│   ├── mae_model.py             # MAE architecture
│   └── encoder.py               # Encoder loader
│
├── training/
│   ├── dataset_loader.py        # Data loading utilities
│   └── train_mae.py             # MAE training script
│
├── inference/
│   ├── extract_features.py      # Extract feature vectors
│   └── analyze_region.py        # Regional analysis
│
├── utils/
│   ├── config.py                # Configuration management
│   └── visualization.py         # Visualization utilities
│
├── checkpoints/                 # Saved model weights
│
└── requirements.txt             # Python dependencies
