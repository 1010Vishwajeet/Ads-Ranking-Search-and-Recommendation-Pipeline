import pandas as pd
import sqlite3

class SQLFeatureTransformer:
    def __init__(self, db_path=':memory:'):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()

    def load_dataframe(self, df: pd.DataFrame, table_name: str = 'data'):
        df.to_sql(table_name, self.conn, if_exists='replace', index=False)

    def transform(self, sql_query: str) -> pd.DataFrame:
        try:
            result_df = pd.read_sql_query(sql_query, self.conn)
            return result_df
        except Exception as e:
            raise RuntimeError(f"SQL Transformation failed: {e}")

    def close(self):
        self.conn.close()


if __name__ == "__main__":
    # Example usage
    df = pd.DataFrame({
        'user_id': [1, 2, 3],
        'clicks': [5, 3, 8],
        'impressions': [10, 7, 12]
    })
    transformer = SQLFeatureTransformer()
    transformer.load_dataframe(df)
    result = transformer.transform("""
        SELECT user_id,
               clicks,
               impressions,
               CAST(clicks AS FLOAT)/impressions AS ctr
        FROM data
    """)
    print(result)
    transformer.close()
