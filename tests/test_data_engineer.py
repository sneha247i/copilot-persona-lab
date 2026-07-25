import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from data_engineer import validate_users_dataframe


def test_validate_users_dataframe_marks_valid_rows_and_invalid_rows():
    df = pd.DataFrame(
        {
            "email": ["user@example.com", "invalid", None],
            "age": [25, 17, 20],
            "username": ["validUser", "bad-user", "ok2"],
        }
    )

    result = validate_users_dataframe(df)

    assert result["is_valid"].tolist() == [True, False, False]
