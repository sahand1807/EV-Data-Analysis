# Electric Vehicle Specifications Analysis

A comprehensive data science project analyzing the Electric Vehicle (EV) market through detailed specifications data from 470+ vehicle models. This project demonstrates end-to-end data analysis, visualization, and machine learning techniques applied to the automotive industry.

## Project Overview

This analysis explores the current state of the electric vehicle market by examining key specifications including battery capacity, driving range, charging capabilities, performance metrics, and physical characteristics. The project aims to uncover insights about EV technology trends, market segmentation, and predictive relationships between vehicle specifications.

## Dataset

**Source:** [Kaggle - Electric Vehicle Specifications Dataset 2025](https://www.kaggle.com/datasets/urvishahir/electric-vehicle-specifications-dataset-2025)

**Size:** 470+ electric vehicle models

**Key Features:**
- **Vehicle Identification:** Brand, model, body type, segment
- **Battery & Efficiency:** Battery capacity (kWh), efficiency (Wh/km), driving range (km)
- **Charging:** DC fast-charging power (kW), connector standards
- **Performance:** Top speed, 0-100 km/h acceleration, torque
- **Physical Specs:** Dimensions (length, width, height), cargo volume, seating capacity
- **Technical Details:** Drivetrain configuration (AWD/RWD/FWD), towing capacity

## Project Structure

```
EV-Data-Analysis/
├── data/
│   ├── raw/                    # Original dataset
│   └── processed/              # Cleaned and transformed data
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_eda_visualizations.ipynb
│   ├── 04_feature_engineering.ipynb
│   └── 05_machine_learning.ipynb
├── src/
│   └── utils.py               # Helper functions and utilities
├── reports/
│   └── figures/               # Generated visualizations
├── requirements.txt           # Project dependencies
└── README.md
```

## Installation & Setup

### Prerequisites
- Python 3.11 or higher
- pip package manager

### Environment Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd EV-Data-Analysis
```

2. Create and activate virtual environment:
```bash
python3.11 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. Launch Jupyter Notebook:
```bash
jupyter notebook
```

## Analysis Workflow

### Phase 1: Data Exploration
- Load and inspect raw dataset
- Identify data types and structures
- Assess data quality and completeness
- Generate initial statistical summaries

### Phase 2: Data Cleaning
- Handle missing values
- Correct data types
- Standardize categorical variables
- Detect and address outliers
- Remove duplicates

### Phase 3: Exploratory Data Analysis & Visualization
- Distribution analysis of key metrics
- Correlation analysis between features
- Comparative analysis across brands and segments
- Trend identification in EV specifications
- Advanced visualizations using matplotlib and seaborn

### Phase 4: Feature Engineering
- Create derived features
- Encode categorical variables
- Scale and normalize numeric features
- Feature selection and dimensionality reduction

### Phase 5: Machine Learning
- **Problem:** Predict driving range based on vehicle specifications
- **Approach:** Regression modeling
- **Models:** Linear Regression, Random Forest, Gradient Boosting
- **Evaluation:** RMSE, R², cross-validation
- **Additional Analysis:** Feature importance, model interpretation

## Technologies & Libraries

- **Data Manipulation:** pandas, numpy
- **Visualization:** matplotlib, seaborn
- **Machine Learning:** scikit-learn
- **Development Environment:** Jupyter Notebook
- **Version Control:** Git

## Key Findings

*This section will be updated as analysis progresses.*

### Battery & Range Insights
- [To be completed]

### Market Segmentation
- [To be completed]

### Performance Characteristics
- [To be completed]

### Predictive Modeling Results
- [To be completed]

## Future Work

- Incorporate pricing data for cost-benefit analysis
- Time-series analysis of EV technology evolution
- Clustering analysis for market segmentation
- Deep learning models for specification prediction
- Interactive dashboard development

## Project Status

🚧 **In Progress**

- [x] Project setup and environment configuration
- [x] Data exploration framework
- [x] Data cleaning pipeline
- [ ] Exploratory data analysis
- [ ] Feature engineering
- [ ] Machine learning modeling
- [ ] Final report and documentation

## License

This project uses data licensed under CC BY 4.0. Analysis and code are available for educational and portfolio purposes.

## Contact

For questions or collaboration opportunities, please open an issue in this repository.

---

*Generated as part of a data science portfolio project demonstrating proficiency in Python, pandas, data visualization, and machine learning techniques.*
