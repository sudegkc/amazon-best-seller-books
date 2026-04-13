# Amazon Best Sellers Data Analysis (2009 - 2019) 📚📊

This project is a data analysis study focusing on Amazon's top 50 bestselling books over an 11-year span.

## 📍 Origin & Credits
This project was developed based on the **[Codédex](https://www.codedex.io/)** curriculum.
- **Original Source:** [Analyze Spreadsheet Data with Pandas](https://www.codedex.io/projects/analyze-spreadsheet-data-with-pandas-chatgpt) by Codédex.
- **Enhancements:** I have expanded the original tutorial by implementing custom data visualizations with `Matplotlib` and `Seaborn` to provide deeper insights into the dataset.

## 🚀 Project Overview
The objective is to analyze market trends in the publishing industry. I used `Pandas` to clean and process the `bestsellers.csv` dataset, deriving statistical insights about author performance and pricing strategies.

### Key Features:
- **Data Cleaning:** Handling duplicates and renaming columns for better schema management.
- **Statistical Analysis:** Calculating average ratings per genre and identifying top-performing authors.
- **Visualizations:** (Added Feature) Generated charts to visualize the distribution of Fiction vs. Non-Fiction and price trends over the years.

## 🧰 Tech Stack
- **Python 3.x**
- **Pandas:** Data manipulation.
- **Matplotlib & Seaborn:** Analytical visualizations.
- **Virtual Environment (venv):** Dependency management.

## ⚙️ Installation & Setup
To run this project locally, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/sudegkc/amazon-best-sellers-analysis.git](https://github.com/sudegkc/amazon-best-sellers-analysis.git)
2. Create and Activate Virtual Environment:
   python -m venv .venv
   # Windows: .\ .venv\Scripts\activate | Mac: source .venv/bin/activate
3. Install Dependencies:
   pip install -r requirements.txt
4.Run the Analysis:
  python main.py
