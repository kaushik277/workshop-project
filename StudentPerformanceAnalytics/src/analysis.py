def calculate_metrics(df):

    df["Average"] = (
        df["Math"] +
        df["Science"] +
        df["English"]
    ) / 3

    def category(avg):
        if avg >= 75:
            return "Excellent"
        elif avg >= 50:
            return "Average"
        else:
            return "At Risk"

    df["Category"] = df["Average"].apply(category)

    return df