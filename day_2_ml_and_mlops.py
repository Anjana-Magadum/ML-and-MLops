"""
Day 2 - ML and MLOps

Topics:
1. Google Colab
2. NumPy and Pandas
3. NumPy array properties
4. Importing CSV and JSON data
5. Displaying and understanding DataFrame records
6. Matplotlib
7. Seaborn
8. Scikit-learn
9. Student performance prediction using Linear Regression
"""

import os
import tempfile
import numpy as np
import pandas as pd

import matplotlib
matplotlib.use("Agg")  # Safe for scripts and non-interactive notebooks.
import matplotlib.pyplot as plt

import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


print("=" * 70)
print("1. GOOGLE COLAB")
print("=" * 70)
print("""
Google Colab is an online Python/Jupyter environment.

Purpose:
- Run Python and machine learning code in a browser.
- No local setup is normally required.
- Provides free CPU resources and optional GPU/TPU support.
- Makes notebooks easy to share.

Basic Colab steps:
1. Open https://colab.research.google.com/
2. Create a new notebook.
3. Add code or text cells.
4. Run a code cell with Shift + Enter.
5. Upload files using:
   from google.colab import files
   files.upload()
6. Install an extra package:
   !pip install pandas numpy matplotlib seaborn scikit-learn
""")


print("\n" + "=" * 70)
print("2. NUMPY AND PANDAS")
print("=" * 70)
print("""
NumPy:
- NumPy means Numerical Python.
- Its main structure is the multidimensional ndarray.
- It is fast for numerical calculations, matrix operations and vectorization.
- Example: [1, 2, 3] * 2 is [1, 4, 9]? In Python, list * 2 repeats the
  list. NumPy does element-wise multiplication: np.array([1, 2, 3]) * 2
  produces [2, 4, 6].

Pandas:
- Pandas is used for cleaning and analyzing tabular data.
- Series: one-dimensional labeled data.
- DataFrame: two-dimensional rows and columns.
- Index: labels for rows.
- Column labels: names of the variables.
""")


print("\nPackage versions:")
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Seaborn:", sns.__version__)

print("\nNumPy example:")
numbers = np.array([10, 20, 30, 40])
print("Array:", numbers)
print("All values multiplied by 2:", numbers * 2)
print("Mean:", numbers.mean())
print("Sum:", numbers.sum())

print("\nPandas Series and DataFrame example:")
marks_series = pd.Series([70, 80, 90], name="marks")
print(marks_series)

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Neha", "Kiran"],
    "age": [20, 21, 19, 22],
    "study_hours": [2, 4, 6, 3],
    "attendance": [70, 85, 92, 78],
})
print(students)


print("\n" + "=" * 70)
print("3. IMPORTANT NUMPY ARRAY PROPERTIES")
print("=" * 70)
matrix = np.array([[1, 2, 3], [4, 5, 6]])

print("Array:")
print(matrix)
print("ndim (number of dimensions):", matrix.ndim)
print("shape (rows, columns):", matrix.shape)
print("size (total elements):", matrix.size)
print("dtype (element data type):", matrix.dtype)
print("itemsize (bytes per element):", matrix.itemsize)
print("nbytes (total bytes):", matrix.nbytes)
print("T (transposed array):")
print(matrix.T)

print("\nCreating arrays:")
print("np.arange:", np.arange(0, 10, 2))
print("np.zeros:", np.zeros((2, 3)))
print("np.ones:", np.ones((2, 3), dtype=int))
print("np.linspace:", np.linspace(0, 1, 5))


print("\n" + "=" * 70)
print("4. IMPORTING CSV AND JSON DATA")
print("=" * 70)

with tempfile.TemporaryDirectory() as temp_directory:
    csv_path = os.path.join(temp_directory, "students.csv")
    json_path = os.path.join(temp_directory, "students.json")

    # Save sample data to demonstrate file imports.
    students.to_csv(csv_path, index=False)
    students.to_json(json_path, orient="records", indent=2)

    csv_data = pd.read_csv(csv_path)
    json_data = pd.read_json(json_path)

    print("CSV import:")
    print(csv_data)
    print("\nJSON import:")
    print(json_data)

    # Common real-file usage:
    # df = pd.read_csv("student_data.csv")
    # df = pd.read_json("student_data.json")


print("\n" + "=" * 70)
print("5. DISPLAYING AND INSPECTING DATAFRAME RECORDS")
print("=" * 70)

print("df.head() -> first five rows:")
print(students.head())

print("\ndf.tail() -> last five rows:")
print(students.tail())

print("\ndf.sample(2) -> two randomly selected rows:")
print(students.sample(2, random_state=42))

print("\ndf.columns -> column names:")
print(students.columns)

print("\ndf.info() -> column types and missing values:")
students.info()

print("\ndf.shape -> (number of rows, number of columns):")
print(students.shape)

print("\ndf.describe() -> summary statistics for numeric columns:")
print(students.describe())

print("\nSelecting a column:")
print(students["name"])

print("\nSelecting rows and columns with loc:")
print(students.loc[0:2, ["name", "study_hours"]])

print("\nSelecting by position with iloc:")
print(students.iloc[:, 0:3])

print("\nMissing values:")
print(students.isnull().sum())


print("\n" + "=" * 70)
print("6. MATPLOTLIB")
print("=" * 70)
print("""
Matplotlib is a Python library for creating static, interactive and animated plots.
It is useful for controlling chart details such as title, labels, colors and axes.

Common chart types:
- Bar chart: compare categories.
- Pie chart: show proportions of a whole.
- Histogram: show frequency distribution of a numeric variable.
- Line chart: show changes over time or sequence.
- Scatter plot: show relationship between two numeric variables.
""")

plot_directory = tempfile.mkdtemp(prefix="day2_ml_plots_")

plt.figure(figsize=(7, 4))
plt.bar(students["name"], students["study_hours"], color="skyblue")
plt.title("Study Hours by Student")
plt.xlabel("Student")
plt.ylabel("Study Hours")
plt.tight_layout()
plt.savefig(os.path.join(plot_directory, "bar_chart.png"))
plt.close()

plt.figure(figsize=(7, 4))
plt.pie(
    students["attendance"],
    labels=students["name"],
    autopct="%1.1f%%",
    startangle=90,
)
plt.title("Attendance Distribution")
plt.tight_layout()
plt.savefig(os.path.join(plot_directory, "pie_chart.png"))
plt.close()

study_hours = np.array([2, 3, 4, 4, 5, 5, 5, 6, 7, 8])
plt.figure(figsize=(7, 4))
plt.hist(study_hours, bins=5, color="orange", edgecolor="black")
plt.title("Study Hours Histogram")
plt.xlabel("Study Hours")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(os.path.join(plot_directory, "histogram.png"))
plt.close()

print("Matplotlib charts saved in:", plot_directory)


print("\n" + "=" * 70)
print("7. SEABORN")
print("=" * 70)
print("""
Seaborn is a Python data visualization library built on top of Matplotlib.
It provides attractive statistical plots and simpler syntax.

Why use Seaborn?
- Better default styles and colors.
- Easy creation of statistical charts.
- Works naturally with Pandas DataFrames.
- Useful for distributions and relationships:
  scatterplot, boxplot, histplot, heatmap and pairplot.
""")

sns.set_theme(style="whitegrid")

plt.figure(figsize=(7, 4))
sns.barplot(data=students, x="name", y="study_hours")
plt.title("Seaborn Bar Plot")
plt.tight_layout()
plt.savefig(os.path.join(plot_directory, "seaborn_bar.png"))
plt.close()

correlation = students[["age", "study_hours", "attendance"]].corr()
plt.figure(figsize=(6, 4))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(os.path.join(plot_directory, "seaborn_heatmap.png"))
plt.close()

print("Seaborn charts saved in:", plot_directory)


print("\n" + "=" * 70)
print("8. SCIKIT-LEARN")
print("=" * 70)
print("""
Scikit-learn is a Python library for machine learning.

It provides tools for:
- Regression
- Classification
- Clustering
- Data preprocessing
- Model selection
- Train-test splitting
- Model evaluation

Typical ML workflow:
1. Load data.
2. Separate features X and target y.
3. Split data into training and testing sets.
4. Create a model.
5. Train the model with fit().
6. Predict with predict().
7. Measure accuracy or error.
""")


print("\n" + "=" * 70)
print("9. STUDENT PERFORMANCE PREDICTOR USING LINEAR REGRESSION")
print("=" * 70)
print("""
Linear Regression predicts a continuous target value.

Example:
Target y = performance score
Features X = study_hours and attendance

Model equation:
y = b0 + b1 * study_hours + b2 * attendance

b0 is the intercept and b1/b2 are coefficients.
""")

# Expanded example dataset. Real projects should use a real and sufficiently
# large dataset instead of a small demonstration dataset.
student_performance = pd.DataFrame({
    "study_hours": [1, 2, 2.5, 3, 4, 4.5, 5, 6, 7, 8],
    "attendance": [55, 60, 65, 72, 75, 82, 85, 88, 92, 95],
    "score": [40, 48, 55, 58, 68, 75, 78, 85, 90, 96],
})

print("Dataset:")
print(student_performance)

X = student_performance[["study_hours", "attendance"]]
y = student_performance["score"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nIntercept:", round(model.intercept_, 2))
print("Coefficients:")
for feature, coefficient in zip(X.columns, model.coef_):
    print(f"- {feature}: {round(coefficient, 2)}")

print("\nActual test scores:", y_test.tolist())
print("Predicted test scores:", np.round(predictions, 2).tolist())
print("Mean Absolute Error:", round(mean_absolute_error(y_test, predictions), 2))
print("R-squared score:", round(r2_score(y_test, predictions), 2))

new_student = pd.DataFrame({
    "study_hours": [5.5],
    "attendance": [90],
})
predicted_score = model.predict(new_student)[0]
print(
    "\nPredicted score for 5.5 study hours and 90% attendance:",
    round(predicted_score, 2),
)

print("\nDay 2 ML and MLOps examples completed successfully.")
