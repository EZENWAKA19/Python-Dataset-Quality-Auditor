
# Python Dataset Quality Auditor

A modular Python application for automatically inspecting datasets, identifying data quality problems, validating dataset structures, and generating audit reports.

## 1. Project Overview

Data quality is an important requirement in data analysis, machine learning, and research. Missing observations, duplicate records, unexpected data types, outliers, and invalid values can affect the reliability of analytical results.

I developed this project to practise building a reusable Python application that can identify common dataset quality problems systematically.

Rather than relying on a single notebook containing all the analysis, I organised the application into independent Python modules. Each module performs a specific task and can be tested separately.

The application currently supports CSV datasets.

## 2. Project Objectives

The objectives are to:

- Inspect dataset dimensions, columns, data types, and memory usage.
- Identify missing observations and calculate dataset completeness.
- Detect exact duplicate records and repeated identifiers.
- Compare actual dataset structures against an expected schema.
- Identify numerical outliers using the Interquartile Range (IQR) method.
- Validate numerical ranges and permitted categorical values.
- Generate machine-readable and human-readable audit reports.
- Apply unit and integration testing to verify application behaviour.

## 3. Features

### Dataset inspection
- Total rows and columns.
- Column names and data types.
- Memory usage.
- Number of unique values.
- Completely empty columns.

### Missing-value analysis
- Missing values per column.
- Missing-value percentages.
- Total missing cells.
- Overall dataset completeness.

### Duplicate detection
- Exact duplicate records.
- Repeated identifier values.
- Records associated with repeated identifiers.

### Schema validation
- Missing expected columns.
- Unexpected columns.
- Data type mismatches.
- Overall schema validity.

### Outlier detection
Uses the Interquartile Range method:

    IQR = Q3 - Q1

    Lower Bound = Q1 - 1.5 * IQR
    Upper Bound = Q3 + 1.5 * IQR

Values outside these boundaries are flagged as potential outliers.

### Data-value validation
Supports:
- Minimum and maximum numerical limits.
- Allowed categorical values.
- Identification of invalid records.

### Report generation
Generates three report formats:

- JSON
- CSV
- Plain text

## 4. Project Architecture

```text
python-dataset-quality-auditor/
│
├── data/
│   └── sample_dataset.csv
│
├── notebooks/
│
├── results/
│   ├── figures/
│   └── reports/
│       ├── dataset_audit_report.json
│       ├── dataset_audit_report.txt
│       └── dataset_audit_summary.csv
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── inspector.py
│   ├── missing_values.py
│   ├── duplicates.py
│   ├── validation.py
│   ├── outliers.py
│   ├── value_validation.py
│   ├── report_generator.py
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_inspector.py
│   ├── test_missing_values.py
│   ├── test_duplicates.py
│   ├── test_validation.py
│   ├── test_outliers.py
│   ├── test_value_validation.py
│   ├── test_report_generator.py
│   └── test_main.py
│
├── checkpoints/
│   └── progress.json
│
├── requirements.txt
├── .gitignore
└── README.md
