def summary(df):

    top_student = df.loc[df["Average"].idxmax()]

    print("\nTOP STUDENT")
    print(top_student["Student"])

    risk = df[df["Category"] == "At Risk"]

    print("\nAT RISK STUDENTS")
    print(risk["Student"].tolist())