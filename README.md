# Online Retail: Cohort Analysis and Other Stories

## Overview
This project performs comprehensive sales analytics on the Online Retail II dataset from UCI Machine Learning Repository. The analysis includes customer cohort analysis, sales trends, product insights, and customer behavior patterns.

## Dataset
- **Source**: Online Retail II UCI dataset
- **Records**: 1,067,371 transactions
- **Time Period**: Historical retail transactions
- **Features**: Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country

## Key Analyses

### 1. Data Exploration & Cleaning
- Data type conversions and formatting
- Handling missing values
- Creating derived features (Total transaction value)

### 2. Product Analysis
- Most and least expensive products
- Product performance metrics
- Sales volume by product categories

### 3. Sales Analytics
- Sales trends over time
- Geographic analysis by country
- Customer purchase patterns
- Revenue analysis

### 4. Cohort Analysis
- Customer retention rates
- Cohort-based purchase behavior
- Average sales quantity by cohort
- Customer lifetime value analysis

### 5. Customer Segmentation
- RFM (Recency, Frequency, Monetary) analysis
- Customer clustering
- High-value customer identification

## Project Structure
```
.
├── main.py                 # Main analysis script
├── online_retail_II.csv    # Dataset
├── README.md               # Project documentation
├── .gitignore             # Git ignore file
├── agents/                # Agent configurations for development
├── claude-code-templates/ # Development templates and tools
└── GPT-Prompt-Hub/        # Senior engineering principles
```

## Technologies Used
- **Python 3.x**
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computations
- **plotly** - Interactive visualizations
- **datetime** - Date/time operations

## Getting Started

### Prerequisites
```bash
pip install pandas numpy plotly
```

### Running the Analysis
```bash
python main.py
```

## Development Resources
This repository includes several development resources:
- **agents/**: Specialized agent configurations for various development tasks
- **claude-code-templates/**: CLI tools and templates for rapid development
- **GPT-Prompt-Hub/**: Senior engineering principles and best practices

## Future Enhancements
- [ ] Interactive dashboard with Streamlit/Dash
- [ ] Machine learning models for sales forecasting
- [ ] Customer churn prediction
- [ ] Product recommendation system
- [ ] Automated reporting functionality

## Contributing
Feel free to fork this repository and submit pull requests with improvements or additional analyses.

## License
This project is open source and available under the MIT License.