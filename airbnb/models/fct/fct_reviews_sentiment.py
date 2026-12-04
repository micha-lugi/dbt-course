from textblob import TextBlob

def sentiment_analysis(text):
    """Return a polarity score between -1 (negative) and 1 (positive)."""
    if text is None or not isinstance(text, str) or not text.strip():
        return None
    return TextBlob(text).sentiment.polarity

def model(dbt, session):
    dbt.config(
        materialized="table",
        packages=["snowflake-connector-python[pandas]", "textblob"]
    )

    reviews_df = dbt.ref("fct_reviews")

    df = reviews_df.to_pandas()

    df["SENTIMENT_SCORE"] = df["REVIEW_TEXT"].apply(sentiment_analysis)

    # return final dataset (Pandas DataFrame)
    return df