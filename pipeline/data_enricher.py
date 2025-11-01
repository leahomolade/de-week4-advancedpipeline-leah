import pandas as pd

class DataEnricher:
    def __init__(self, products, users):
        """
        Initialize the DataEnricher with raw product and user data.
        """
        self.products = pd.DataFrame(products)
        self.users = pd.DataFrame(users)

    def enrich(self):
        """
        Combine product and user data, calculate revenue, and handle missing users.
        """
        # Flatten user information (username, email, name)
        user_details = self.users[['id', 'username', 'email']].copy()
        user_details.rename(columns={'id': 'userId'}, inplace=True)

        # Merge product and user info (left join)
        enriched = pd.merge(self.products, user_details, on='userId', how='left')

        # Safely calculate revenue = price * quantity (from rating.count)
        if 'rating' in enriched.columns:
            enriched['quantity'] = enriched['rating'].apply(lambda r: r.get('count') if isinstance(r, dict) else 0)
        else:
            enriched['quantity'] = 0

        enriched['revenue'] = enriched['price'] * enriched['quantity']

        return enriched
