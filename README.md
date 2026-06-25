# 📈 Market Intelligence Pipeline

A production-oriented Python pipeline for collecting, processing, analyzing, and storing market-related social media data. The project demonstrates modern software engineering practices including modular architecture, concurrent processing, feature engineering, reporting, and efficient data storage.

---

# Features

- Modular project architecture
- Data collection abstraction through collector interface
- Text cleaning and normalization
- Duplicate detection
- TF-IDF feature extraction
- Trading signal generation
- Confidence score calculation
- Batch processing
- Concurrent processing using ThreadPoolExecutor
- Progress tracking with tqdm
- Structured logging
- Parquet and CSV export
- JSON report generation
- Visualization of trading signals
- Unit-test friendly architecture

---

# Project Structure

```
market-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│
├── reports/
│   ├── figures/
│   └── json/
│
├── src/
│   ├── collectors/
│   ├── features/
│   ├── models/
│   ├── processing/
│   ├── reporting/
│   ├── storage/
│   ├── utils/
│   ├── visualization/
│   ├── config.py
│   ├── pipeline.py
│   └── main.py
│
├── tests/
│
├── requirements.txt
└── README.md
```

---

# Pipeline Architecture

```
Collector
     │
     ▼
Tweet Model
     │
     ▼
Text Cleaning
     │
     ▼
Deduplication
     │
     ▼
Feature Engineering
(TF-IDF)
     │
     ▼
Trading Signal Engine
     │
     ▼
Confidence Calculation
     │
     ▼
Batch Processing
     │
     ▼
Concurrent Processing
     │
     ▼
Parquet / CSV Storage
     │
     ▼
JSON Reports
     │
     ▼
Visualizations
```

---

# Technologies Used

- Python 3.11+
- Selenium (collector framework)
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- PyArrow
- tqdm
- Loguru
- TextBlob
- pytest

---

# Installation

Clone the repository:

```bash
git clone <repository-url>
cd market-intelligence
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it.

Windows:

```bash
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Project

Execute the pipeline:

```bash
python -m src.main
```

---

# Output

The pipeline generates:

## Processed Data

```
data/processed/
    tweets.parquet
    tweets.csv
```

## Reports

```
reports/json/
    processing_report.json
```

## Figures

```
reports/figures/
    signal_distribution.png
```

---

# Trading Signal

Each processed record includes:

- Trading Signal
- Confidence Score
- Cleaned Text
- Engagement Metrics
- Metadata

---

# Performance Optimizations

- Batch Processing
- ThreadPoolExecutor
- Progress Bars
- Duplicate Removal
- Memory Efficient Storage
- Compressed Parquet Files
- Structured Logging

---

# Testing

Run the test suite:

```bash
pytest
```

---

# Future Improvements

- Additional feature engineering
- Expanded sentiment models
- Dashboard integration
- Real-time streaming pipeline
- Time-series analytics
- Additional visualization modules

---

# License

This project is intended for educational and portfolio purposes.

---

# Author

**Shlesha Shah**

Data Analyst | Python Developer | Financial Analytics
