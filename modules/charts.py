
import plotly.express as px


def create_steps_chart(df):
    """
    Create a daily step-count bar chart.
    """

    fig = px.bar(
        df,
        x="date",
        y="steps",
        title="Daily Step Count",
        labels={
            "date": "Date",
            "steps": "Number of Steps"
        },
        text="steps"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Steps",
        template="plotly_white"
    )

    return fig


def create_workout_chart(df):
    """
    Create a daily workout-duration bar chart.
    """

    fig = px.bar(
        df,
        x="date",
        y="workout_minutes",
        title="Daily Workout Duration",
        labels={
            "date": "Date",
            "workout_minutes": "Workout Minutes"
        },
        text="workout_minutes"
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Workout Minutes",
        template="plotly_white"
    )

    return fig


def create_progress_chart(df):
    """
    Create a daily step-progress line chart.
    """

    fig = px.line(
        df,
        x="date",
        y="steps",
        title="Step Progress Over Time",
        labels={
            "date": "Date",
            "steps": "Number of Steps"
        },
        markers=True
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Steps",
        template="plotly_white"
    )

    return fig
