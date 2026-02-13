# Financial Chatbot (Prototype)

## Project Overview
This project is a rule-based financial chatbot prototype developed as part of the BCG GenAI Consulting simulation. The chatbot is designed to transform structured financial data extracted from 10-K reports into simple, interactive insights. The goal of this prototype is to demonstrate how predefined financial queries can be mapped to structured financial data and returned in an accessible, user-friendly format.

This chatbot currently supports financial data (2023, 2024 & 2025)for:
- Microsoft
- Apple
- Tesla

## How the Chatbot Works

The chatbot operates using a rule-based logic system.

### 1. Data Layer

Financial data is loaded from an Excel file (gfc_task1_financials_with_analysis.xlsx). The dataset is cleaned and standardized (column formatting, company normalization, fiscal year conversion). Company names are dynamically extracted from the dataset (no hardcoding).

### 2. Rule-Based Query Matching

The chatbot uses predefined queries and maps them directly to specific financial columns. When a user selects or submits a query:
- The selected company is identified.
- The latest available fiscal year is determined.
- The relevant financial metric is retrieved from the dataset.
- A formatted, user-friendly response is generated.

### 3. UI Layer (Streamlit)

The chatbot interface is built using Streamlit and includes:
- Company dropdown (dynamically populated from the dataset)
- Predefined query buttons
- Chat-style message history
- Clear chat functionality
- Input box for user interaction
The interface simulates a conversational chatbot while maintaining deterministic rule-based behavior.

## Supported Predefined Queries

The chatbot currently supports the following queries:
- What is the total revenue?
- What is the net income?
- What are the total assets?
- What are the total liabilities?
- How has net income changed over the last year?

For the net income change query:
- The chatbot calculates year-over-year change.
- It reports the direction (increased/decreased/stayed the same).
- It displays both absolute and percentage change.

## Project Structure

``` text
gfc-chatbot/
│
├── app.py                          # Main Streamlit application
├── gfc_task1_financials_with_analysis.xlsx
│
└── src/
    ├── __init__.py
    ├── data_loader.py              # Data ingestion and cleaning
    ├── chatbot_logic.py            # Rule-based response engine
    └── ui_components.py            # Streamlit UI components
```
This modular structure separates:
- Data handling
- Business logic
- UI components
This improves maintainability and scalability.

## How to Run the Application

- 1. Install dependencies
``` bash
pip install streamlit pandas openpyxl
```
- 2. Run the application
``` bash
streamlit run app.py
```
The application will open in your browser (typically at http://localhost:8501).

## Data Sources (10-K Filings)

The financial figures used in this project (Total Revenue, Net Income, Total Assets, Total Liabilities, and Cash Flow from Operating Activities) were manually extracted from the companies’ 10-K filings available on the SEC EDGAR database:

- Microsoft (CIK 789019): https://www.sec.gov/edgar/browse/?CIK=789019&owner=exclude  
- Apple (CIK 320193): https://www.sec.gov/edgar/browse/?CIK=320193&owner=exclude  
- Tesla (CIK 1318605): https://www.sec.gov/edgar/browse/?CIK=1318605&owner=exclude  

From each company page, the last three fiscal-year 10-K filings were used to populate the dataset.

## Limitations

This is a simplified prototype and has the following limitations:
- Only predefined queries are supported.
- The chatbot does not perform natural language understanding.
- It does not support free-form user questions.
- It does not include machine learning or adaptive behavior.
- Financial data is static (not connected to real-time sources).

## Future Enhancements

Potential improvements include:
- Integrating NLP for flexible query understanding.
- Adding more financial metrics and ratios.
- Implementing trend visualizations within the UI.
- Connecting to real-time financial APIs.
- Incorporating machine learning for intelligent response generation.

## Conclusion

This prototype demonstrates how structured financial data can be integrated into a conversational interface using rule-based logic. While simple, it illustrates the foundational concepts required for building scalable AI-powered financial chatbots. It serves as a stepping stone toward more advanced GenAI solutions that could incorporate NLP, machine learning, and real-time financial analytics.