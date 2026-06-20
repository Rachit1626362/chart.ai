AI Data Analysis & Automatic Chart Generator

Automatically analyze datasets and generate professional charts with Python. This tool reads CSV and Excel files, performs data profiling, detects missing values, generates statistical summaries, and creates visualizations without manual configuration.

Features

Supports CSV and Excel files

Automatic dataset analysis

Missing value detection

Statistical summary generation

Histogram creation for numerical columns

Bar charts for categorical data

Correlation heatmap generation

Saves charts as image files

Beginner-friendly and easy to use


Technologies Used

Python 3

Pandas

Matplotlib

Seaborn


Installation

Clone the repository:

git clone https://github.com/rachit1626362/ai-data-analysis.git
cd ai-data-analysis

Install dependencies:

pip install pandas matplotlib seaborn openpyxl

Usage

1. Place your dataset in the project folder.


2. Update the file path inside the script:



file_path = "data.csv"

3. Run the script:



python main.py

Output

The tool automatically generates:

Dataset summary

Missing value report

Statistical analysis

Histograms for numerical columns

Bar charts for categorical columns

Correlation heatmap


All generated charts are saved inside the charts/ folder.

Example Use Cases

Business Analytics

Sales Reporting

Financial Analysis

Student Performance Analysis

Marketing Data Insights

Research and Survey Analysis


Project Structure

ai-data-analysis/
│
├── main.py
├── data.csv
├── requirements.txt
├── README.md
│
└── charts/
    ├── histogram.png
    ├── category_bar.png
    └── correlation_heatmap.png

Future Improvements

AI-generated insights using LLMs

PDF report generation

Interactive dashboards

Support for JSON and SQL databases

Automatic chart recommendations


License

This project is open-source and available under the MIT License.

Author

Rachit Kumar

BCA Student | Cybersecurity Enthusiast | Python Developer

If you find this project useful, consider giving it a ⭐ on GitHub.