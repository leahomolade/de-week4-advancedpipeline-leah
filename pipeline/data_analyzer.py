import pandas as pd

class DataAnalyzer:
    """Analyze seller performance from enriched product data."""

    def __init__(self, enriched_df: pd.DataFrame):
        self.df = enriched_df

    def analyze(self):
        """Return total revenue, product count, and average price per seller."""
        # Group by seller username
        result = (
            self.df.groupby("username")
            .agg(
                total_revenue=pd.NamedAgg(column="revenue", aggfunc="sum"),
                products_sold=pd.NamedAgg(column="id", aggfunc="count"),
                avg_price=pd.NamedAgg(column="price", aggfunc="mean"),
            )
            .reset_index()
        )

        # Convert to dictionary (for easy export later)
        return result.to_dict(orient="records")
