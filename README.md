# 🌍 Self-Supervised Climate Pattern Discovery from Satellite Imagery

### Learning Environmental Patterns from Unlabeled Satellite Data Using Masked Autoencoders (MAE)

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Deep%20Learning-PyTorch-red?logo=pytorch" />
  <img src="https://img.shields.io/badge/Remote%20Sensing-Sentinel--2-green" />
  <img src="https://img.shields.io/badge/Learning-Self--Supervised-purple" />
  <img src="https://img.shields.io/badge/Model-Masked%20Autoencoder-orange" />
</p>

---

## 📌 Overview

**Self-Supervised Climate Pattern Discovery from Satellite Imagery** is a deep learning project that uses self-supervised learning to discover meaningful environmental patterns from large-scale, unlabeled satellite imagery.

The project uses a **Masked Autoencoder (MAE)** to learn useful spatial representations from Sentinel-2 satellite images without requiring large amounts of manually labeled training data.

The learned representations are used to study environmental patterns, vegetation characteristics, water-related patterns, and land-surface changes across multiple years.

The proposed framework aims to support scalable environmental monitoring by combining satellite image processing, self-supervised feature learning, temporal analysis, and geospatial visualization.

## 🎯 Problem Statement

Existing studies on deep learning and self-supervised learning for remote sensing have demonstrated the potential of extracting meaningful features from satellite imagery. However, many existing approaches focus on representation learning, specific downstream tasks, or particular aspects of satellite imagery, leaving scope for a unified pipeline that applies learned representations to multi-year environmental pattern analysis.

Reliable long-term analysis also requires integrating satellite observations across different time periods and evaluating whether the extracted features meaningfully reflect environmental changes.

Therefore, this project aims to develop a self-supervised learning pipeline using a Masked Autoencoder (MAE) to learn useful representations from unlabeled satellite imagery, analyze environmental patterns and changes over time, and establish a foundation for scalable temporal analysis and future prediction while reducing dependence on large amounts of manually labeled data.

## 🎯 Objectives

1. Develop a self-supervised learning pipeline using Masked Autoencoders for satellite imagery.
2. Learn meaningful spatial representations from unlabeled Sentinel-2 satellite images.
3. Extract high-dimensional feature representations for environmental pattern analysis.
4. Analyze multi-year environmental patterns and identify potential changes in vegetation, water bodies, and land surfaces.
5. Visualize environmental patterns through satellite maps, feature analysis, and temporal comparisons.
6. Establish a foundation for future environmental trend prediction using temporal modeling.

## 🌐 Motivation

Satellite imagery provides extensive information about the Earth's surface. However, manually labeling satellite images for every environmental category, region, and time period is expensive and time-consuming.

Traditional supervised learning approaches depend heavily on labeled datasets, which limits their scalability across geographical regions.

Self-supervised learning provides an alternative by allowing models to learn useful representations directly from unlabeled images.

This project explores the use of Masked Autoencoders to learn spatial patterns from satellite imagery and apply the learned representations to environmental monitoring.

## 🛰️ Data Sources

The project primarily uses Sentinel-2 satellite imagery.

**Sentinel-2**

- Source: Copernicus Data Space Ecosystem.
- Satellite mission: Sentinel-2 MSI.
- Data product: Sentinel-2 Level-2A.
- Study region: Mangaluru, Karnataka, India.
- Study period: 2018–2023.
- Spatial resolution: 10 m for selected bands.
- Spectral information: Multispectral satellite observations.

Data source: https://dataspace.copernicus.eu/

Sentinel-2 documentation: https://dataspace.copernicus.eu/data-collections/copernicus-sentinel-missions/sentinel-2

### Study Region

The initial implementation focuses on Mangaluru, Karnataka, India.

The geographical area of interest is used to obtain satellite observations for environmental pattern analysis across multiple years.

## 🧠 Methodology

The proposed framework consists of the following stages:

### 1. Satellite Data Acquisition

- Acquire multi-temporal Sentinel-2 satellite imagery.
- Select the geographical region of interest.
- Collect observations from different years.
- Organize satellite images based on acquisition dates.

### 2. Image Preprocessing

- Prepare satellite images for model training.
- Perform image normalization and preprocessing.
- Handle image dimensions and required input bands.
- Generate consistent image inputs.

### 3. Image Tiling

Large satellite scenes are divided into smaller image tiles of size 128 × 128 pixels.

This allows the model to process satellite imagery efficiently and learn spatial patterns at a smaller scale.

### 4. Masked Autoencoder (MAE)

The project uses a Vision Transformer-based Masked Autoencoder for self-supervised representation learning.

Instead of learning from manually labeled images, the model learns by reconstructing randomly masked image patches.

**Current model configuration:**

| Parameter | Configuration |
|---|---|
| Model | Masked Autoencoder (MAE) |
| Architecture | Vision Transformer |
| Input image size | 128 × 128 |
| Patch size | 16 × 16 |
| Total patches | 64 |
| Masking ratio | 75% |
| Visible patches | Approximately 16 |
| Masked patches | Approximately 48 |
| Embedding dimension | 768 |
| Training epochs | 50 |
| Model parameters | Approximately 112 million |

### 5. Feature Extraction

After training, the encoder extracts high-dimensional representations from satellite image patches.

The learned representations capture useful spatial information and patterns from satellite imagery.

The project uses **768-dimensional feature representations** for subsequent analysis.

### 6. Environmental Pattern Analysis

The extracted features are used to study environmental patterns across multiple years.

The analysis focuses on:

- Vegetation-related patterns.
- Water-related patterns.
- Land-surface characteristics.
- Spatial variations.
- Changes in learned feature representations over time.

### 7. Temporal Analysis

Satellite observations from different years are compared to identify changes in environmental patterns.

The temporal analysis aims to identify:

- Increasing or decreasing trends.
- Changes in environmental feature distributions.
- Differences between earlier and later observations.
- Potential long-term environmental changes.

### 8. Visualization and Reporting

The analysis results are presented through:

- Satellite imagery visualizations.
- Before-and-after comparisons.
- Feature representation analysis.
- Environmental trend graphs.
- Spatial change visualizations.
- Environmental analysis reports.

## 🏗️ System Architecture

The proposed workflow follows this sequence:

```text
       Sentinel-2 Satellite Imagery
                    |
                    v
          Satellite Data Acquisition
                    |
                    v
             Image Preprocessing
                    |
                    v
              Image Tiling
                    |
                    v
          Masked Autoencoder (MAE)
                    |
                    v
            Feature Extraction
                    |
                    v
       768-Dimensional Representations
                    |
                    v
          Temporal Pattern Analysis
                    |
                    v
        Environmental Pattern Analysis
                    |
                    v
       Visualization and Report Generation
                    |
                    v
          Environmental Insights
```

**Future extension:**

A separate temporal forecasting model, such as an LSTM or Temporal Transformer, can be integrated with the learned MAE representations to estimate future environmental patterns.

## 📊 Experimental Results

The current MAE implementation was evaluated using unseen validation images.

| Evaluation Metric | Result |
|---|---:|
| Training epochs | 50 |
| Model parameters | ~112 million |
| Validation images | 5,431 |
| Mean Squared Error (MSE) | 0.0213 |
| Peak Signal-to-Noise Ratio (PSNR) | 16.72 dB |
| Inference throughput | ~34.8 images/second |
| Feature dimension | 768 |
| Input image size | 128 × 128 |
| Masking ratio | 75% |

**Note:** MSE and PSNR measure image reconstruction quality. They should not be interpreted as environmental classification accuracy or ground-truth validation accuracy.

## 🌱 Environmental Analysis

The initial environmental analysis focuses on Mangaluru, Karnataka, using satellite observations from 2018 to 2023.

The learned feature representations are used to investigate changes in environmental patterns.

The analysis includes:

- Multi-year feature comparisons.
- Vegetation-related trend analysis.
- Spatial pattern visualization.
- Environmental change summaries.
- Before-and-after comparisons.

The extracted features are model-derived indicators. Their interpretation as actual vegetation or land-cover changes requires independent validation using reference datasets and field observations.

## 🔮 Future Scope

The project can be extended in several directions:

1. **Temporal Forecasting:** Integrate LSTM or Temporal Transformer architectures to predict future environmental patterns from historical feature representations.
2. **Larger Geographical Coverage:** Extend the framework to different regions across India.
3. **Multispectral Learning:** Explore additional Sentinel-2 spectral bands to improve environmental feature learning.
4. **Ground-Truth Validation:** Compare model-derived environmental indicators with GPS-based field observations and independent reference datasets.
5. **Environmental Monitoring Dashboard:** Develop an interactive platform for visualizing satellite imagery, environmental trends, and analysis reports.
6. **Advanced Change Detection:** Integrate dedicated change-detection models for identifying environmental changes.
7. **Scalable Processing:** Improve large-scale satellite data processing using cloud GPU infrastructure.

## 👥 Potential Users and Applications

| Users | Applications |
|---|---|
| Environmental Organizations | Environmental monitoring and conservation |
| Forestry Departments | Forest and green-cover monitoring |
| Agriculture Departments | Vegetation and agricultural pattern analysis |
| Urban Planning Authorities | Urban expansion and land-use monitoring |
| Disaster Management Authorities | Environmental change monitoring and risk assessment |
| Research Institutions | Climate and remote-sensing research |
| Geospatial Companies | Satellite-based environmental analysis |

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | PyTorch |
| Model Architecture | Vision Transformer, Masked Autoencoder |
| Satellite Data | Sentinel-2 |
| Data Processing | NumPy, Pandas |
| Image Processing | PIL, OpenCV |
| Visualization | Matplotlib |
| Geospatial Processing | Rasterio, GeoPandas (where used) |
| Cloud Infrastructure | Cloud GPU computing |
| Data Source | Copernicus Data Space Ecosystem |

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or above.
- CUDA-compatible NVIDIA GPU recommended for model training.
- Sufficient storage for satellite imagery and model checkpoints.
- Access to Sentinel-2 satellite imagery.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git

cd YOUR_REPOSITORY
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install torch torchvision
pip install numpy pandas matplotlib
pip install pillow opencv-python
pip install rasterio geopandas
```

Install any additional packages required by the implementation.

### 4. Prepare Satellite Data

1. Download Sentinel-2 imagery from the Copernicus Data Space Ecosystem.
2. Select the required geographical area and observation dates.
3. Preprocess the satellite images.
4. Generate 128 × 128 image tiles.
5. Organize the processed data for training.

### 5. Train the MAE Model

Use the training script available in the repository.

```bash
python train.py
```

*Replace this command with the actual training script name if your repository uses a different filename.*

### 6. Extract Features

Load the trained MAE encoder and extract feature representations from the satellite image tiles.

```bash
python feature_extraction.py
```

*This is an illustrative command; adapt it to your actual implementation.*

### 7. Perform Environmental Analysis

```bash
python analysis.py
```

*Use the actual analysis script name from your repository.*

## 📁 Suggested Repository Structure

```text
Self-Supervised-Climate-Pattern-Discovery/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── tiles/
│
├── checkpoints/
│   └── checkpoint_final.pth
│
├── src/
│   ├── data_acquisition.py
│   ├── preprocessing.py
│   ├── tile_generation.py
│   ├── mae_model.py
│   ├── train.py
│   ├── feature_extraction.py
│   └── environmental_analysis.py
│
├── outputs/
│   ├── visualizations/
│   ├── feature_analysis/
│   └── reports/
│
├── notebooks/
│
├── requirements.txt
├── README.md
└── LICENSE
```

*Suggested structure only; update it to reflect the actual files in your repository.*

## 📚 Research References

1. Y. Cong et al., "SatMAE: Pre-training Transformers for Temporal and Multi-Spectral Satellite Imagery," NeurIPS, 2022.
2. X. X. Zhu et al., "Deep Learning in Remote Sensing: A Comprehensive Review and List of Resources," IEEE Geoscience and Remote Sensing Magazine, 2017.
3. M. Reichstein et al., "Deep Learning and Process Understanding for Data-Driven Earth System Science," Nature, 2019.
4. T. Chen et al., "A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)," ICML, 2020.
5. J.-B. Grill et al., "Bootstrap Your Own Latent (BYOL): A New Approach to Self-Supervised Learning," NeurIPS, 2020.
6. O. Mañàs et al., "Seasonal Contrast: Unsupervised Pre-Training from Uncurated Remote Sensing Data," ICCV, 2021.
7. J. Chen et al., "Self-Supervised Change Detection in Multi-View Remote Sensing Images," IEEE Transactions on Geoscience and Remote Sensing, 2021.
8. S. Hu et al., "Self-Supervised Representation Learning for Satellite Imagery," IGARSS, 2021.
9. A. Radford et al., "Learning Transferable Visual Models from Natural Language Supervision (CLIP)," ICML, 2021.
10. A. Dosovitskiy et al., "An Image Is Worth 16x16 Words: Transformers for Image Recognition at Scale," ICLR, 2021.
11. Z. Wang et al., "Self-Supervised Learning in Remote Sensing: A Review," IEEE Geoscience and Remote Sensing Magazine, 2022.

## ⚠️ Limitations

- The environmental indicators derived from learned representations require further independent validation.
- Reconstruction metrics do not establish environmental classification accuracy.
- Changes in satellite observations may be influenced by seasonality, atmospheric conditions, and image preprocessing.
- Future environmental predictions require a separately trained and evaluated temporal forecasting model.
- The initial implementation focuses on a specific geographical region and can be expanded to other regions.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a new branch.
3. Implement your changes.
4. Submit a pull request.

## 📄 License

This project is intended for academic and research purposes. Add an appropriate open-source license, such as MIT, after confirming the licensing requirements of the included code and datasets.

## 👩‍💻 Project Team

Developed as an academic research project by:

- Akshay Shettigar
- Likhith
- Preksha V
- Sneha S Shetty

**Institution:** Sahyadri College of Engineering and Management, Mangaluru, Karnataka, India.

**Project Mentor:** Mr. Ganaraj K.

---

<p align="center">
  <b>Learning from Satellite Imagery. Understanding Environmental Change. Supporting a Sustainable Future. 🌍</b>
</p>
