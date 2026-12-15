
import pandas as pd


REQUIRED_COLUMNS = [
    "Date",
    "Steps",
    "Workout_Minutes"
]


def load_fitness_csv(file):
    """
    Read and validate a fitness CSV file.

    Accepts:
        - A CSV file path
        - A Streamlit uploaded file

    Returns:
        A cleaned Pandas DataFrame.
    """

    try:
        # Read CSV file
        df = pd.read_csv(file)

        if df.empty:
            raise ValueError("The uploaded CSV file is empty.")

        # Normalize column names
        df.columns = [
            str(column).strip().lower().replace(" ", "_")
            for column in df.columns
        ]

        # Expected normalized column names
        required = [
            "date",
            "steps",
            "workout_minutes"
        ]

        # Check required columns
        missing_columns = [
            column for column in required
            if column not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                "Missing required columns: "
                + ", ".join(missing_columns)
            )

        # Keep only required columns
        df = df[required].copy()

        # Remove completely empty rows
        df = df.dropna(how="all")

        if df.empty:
            raise ValueError("No fitness records found.")

        # Validate dates
        df["date"] = pd.to_datetime(
            df["date"],
            errors="coerce"
        )

        if df["date"].isna().any():
            raise ValueError(
                "Invalid or missing dates found. "
                "Use YYYY-MM-DD format."
            )

        # Validate step counts
        df["steps"] = pd.to_numeric(
            df["steps"],
            errors="coerce"
        )

        if df["steps"].isna().any():
            raise ValueError(
                "Steps contains missing or invalid values."
            )

        # Validate workout minutes
        df["workout_minutes"] = pd.to_numeric(
            df["workout_minutes"],
            errors="coerce"
        )

        # Missing workout duration means no workout
        df["workout_minutes"] = (
            df["workout_minutes"].fillna(0)
        )

        # Reject negative values
        if (df["steps"] < 0).any():
            raise ValueError(
                "Step counts cannot be negative."
            )

        if (df["workout_minutes"] < 0).any():
            raise ValueError(
                "Workout minutes cannot be negative."
            )

        # Reject duplicate dates
        if df["date"].duplicated().any():
            raise ValueError(
                "Duplicate dates found. "
                "Each date must have one record."
            )

        # Sort records by date
        df = df.sort_values("date").reset_index(drop=True)

        # Convert steps to whole numbers
        if (df["steps"] % 1 != 0).any():
            raise ValueError(
                "Step counts must be whole numbers."
            )

        if (df["workout_minutes"] % 1 != 0).any():
            raise ValueError(
                "Workout minutes must be whole numbers."
            )

        df["steps"] = df["steps"].astype(int)
        df["workout_minutes"] = (
            df["workout_minutes"].astype(int)
        )

        # Return clean data
        return df

    except pd.errors.EmptyDataError:
        raise ValueError("The uploaded CSV file is empty.")

    except pd.errors.ParserError:
        raise ValueError(
            "Unable to read CSV. Please check its format."
        )
