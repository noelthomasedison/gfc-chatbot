import pandas as pd

PREDEFINED_QUERIES = [
    "What is the total revenue?",
    "What is the net income?",
    "What are the total assets?",
    "What are the total liabilities?",
    "How has net income changed over the last year?"
]

METRIC_COLS = {
    "What is the total revenue?": "total_revenue_(usd_m)",
    "What is the net income?": "net_income_(usd_m)",
    "What are the total assets?": "total_assets_(usd_m)",
    "What are the total liabilities?": "total_liabilities_(usd_m)"
}

def money_m(x) -> str:
    if pd.isna(x):
        return "N/A"
    return f"${x:,.0f}M"

def get_companies(df: pd.DataFrame) -> list[str]:
    return sorted(df["company"].unique().tolist())

def get_years(df: pd.DataFrame) -> list[int]:
    return sorted(df["fiscal_year"].unique().tolist())

def get_latest_year(df: pd.DataFrame, company: str) -> int:
    return int(df[df["company"] == company]["fiscal_year"].max())

def get_value(df: pd.DataFrame, company: str, year: int, col: str):
    row = df[(df["company"] == company) & (df["fiscal_year"] == year)]
    if row.empty:
        return None
    return row.iloc[0][col]

def net_income_change_last_year(df: pd.DataFrame, company: str):
    latest = get_latest_year(df, company)
    prev = latest - 1

    curr_val = get_value(df, company, latest, "net_income_(usd_m)")
    prev_val = get_value(df, company, prev, "net_income_(usd_m)")

    if curr_val is None or prev_val is None or pd.isna(curr_val) or pd.isna(prev_val) or prev_val == 0:
        return None

    diff = curr_val - prev_val
    pct = (diff / prev_val) * 100
    direction = "increased" if diff > 0 else "decreased" if diff < 0 else "stayed the same"
    return latest, prev, diff, pct, direction

def bot_response(df: pd.DataFrame, query: str, company: str) -> str:
    company = company.strip().lower()
    latest_year = get_latest_year(df, company)

    if query in METRIC_COLS:
        col = METRIC_COLS[query]
        val = get_value(df, company, latest_year, col)
        if val is None:
            return "I couldn't find that value in the dataset."
        return f"{company.title()}'s {col} in {latest_year} is {money_m(val)}."

    if query == "How has net income changed over the last year?":
        result = net_income_change_last_year(df, company)
        if result is None:
            return "I couldn't compute the change (missing previous year data)."
        latest, prev, diff, pct, direction = result
        return f"{company.title()}'s net income {direction} from {prev} to {latest} by {money_m(abs(diff))} ({pct:.1f}%)."

    return (
        "Sorry, I can only answer predefined queries.\n\nSupported queries:\n- "
        + "\n- ".join(PREDEFINED_QUERIES)
    )
