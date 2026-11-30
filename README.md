# Student Performance Analytics

"df" stands for DataFrame. It is a Pandas data structure used to store tabular data in rows and columns. In our project, the student data from the CSV file is loaded into a DataFrame called `df`, and all analysis, calculations, visualizations, and summaries are performed using this DataFrame.

## Student Classification Thresholds

To evaluate student performance, the project categorizes each student based on their marks/percentage using the following thresholds:

* **Excellent (`>= 75`):** Students scoring 75 or above.
* **Average (`>= 50` and `< 75`):** Students scoring between 50 and 74.
* **At Risk (`< 50`):** Students scoring below 50 who may need additional academic support.
