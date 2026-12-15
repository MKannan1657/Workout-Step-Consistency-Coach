
def calculate_fitness_metrics(df):
    """
    Calculate fitness statistics from cleaned CSV data.

    Parameters:
        df: Clean Pandas DataFrame

    Returns:
        Dictionary containing fitness metrics.
    """

    if df.empty:
        raise ValueError("No fitness data available.")

    # Total steps
    total_steps = int(df["steps"].sum())

    # Average daily steps
    average_steps = round(df["steps"].mean(), 2)

    # Total workout duration
    total_workout_minutes = int(
        df["workout_minutes"].sum()
    )

    # Count days with workouts
    workout_days = int(
        (df["workout_minutes"] > 0).sum()
    )

    # Total recorded days
    total_days = len(df)

    # Workout consistency percentage
    consistency_rate = round(
        (workout_days / total_days) * 100, 2
    )

    # Best step day
    best_day_index = df["steps"].idxmax()
    best_step_day = df.loc[best_day_index, "date"]

    # Lowest step day
    lowest_day_index = df["steps"].idxmin()
    lowest_step_day = df.loc[lowest_day_index, "date"]

    # Highest and lowest step counts
    highest_steps = int(df["steps"].max())
    lowest_steps = int(df["steps"].min())

    # Prepare result
    metrics = {
        "total_steps": total_steps,
        "average_steps": average_steps,
        "total_workout_minutes": total_workout_minutes,
        "workout_days": workout_days,
        "total_days": total_days,
        "consistency_rate": consistency_rate,
        "best_step_day": best_step_day.strftime("%Y-%m-%d"),
        "highest_steps": highest_steps,
        "lowest_step_day": lowest_step_day.strftime("%Y-%m-%d"),
        "lowest_steps": lowest_steps
    }

    return metrics
