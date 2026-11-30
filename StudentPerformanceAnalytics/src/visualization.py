import matplotlib.pyplot as plt

def bar_chart(df):

    plt.figure(figsize=(8,5))

    plt.bar(
        df["Student"],
        df["Average"]
    )

    plt.title("Average Marks")
    plt.xlabel("Students")
    plt.ylabel("Average Marks")

    plt.savefig("charts/bar_chart.png")
    plt.close()