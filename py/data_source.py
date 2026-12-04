import turso_serverless
import pandas as pd
from typing import Any, Optional, Sequence


def run_query(
    sql: str,
    url: str,
    token: str,
    params: Optional[Sequence[Any]] = None,
) -> pd.DataFrame:
    """
    Runs a SQL query on the given SQLite database connection.

    Args:
        sql (str): The SQL query to execute.
        url (str): The database URL.
        token (str): The authentication token.
        params (Optional[Sequence[Any]]): The parameters for the SQL query.

    Returns:
        pd.DataFrame: The result of the SQL query as a 
        pandas DataFrame.
    """
    with turso_serverless.connect(url, auth_token=token) as conn:
        return pd.read_sql(sql, conn, params=params or [])