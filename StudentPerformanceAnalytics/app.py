from src.data_loader import load_data
from src.analysis import calculate_metrics
from src.visualization import bar_chart
from src.ai_summary import summary

df = load_data("data/students.csv")

df = calculate_metrics(df)

print(df)

bar_chart(df)

summary(df)