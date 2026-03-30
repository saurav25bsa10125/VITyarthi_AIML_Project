##  Student Performance Predictor (Machine Learning Project)

##  Overview

This project predicts student marks based on their daily habits using Machine Learning.
It uses factors like **study hours, sleep hours, and attendance** to estimate academic performance.

The aim is to understand how different habits influence student results and to apply machine learning concepts to a real-world problem.

---

##  Features

* Predicts marks based on input values
* Uses Linear Regression model
* Simple and easy-to-understand implementation
* Beginner-friendly ML project

---

##  Machine Learning Approach

* **Type:** Supervised Learning
* **Algorithm:** Linear Regression

### Input Features:

* Study Hours
* Sleep Hours
* Attendance (%)

### Output:

* Predicted Marks

---

##  Dataset

The dataset is manually created and contains records of student habits and corresponding marks.

Example:

| Study Hours | Sleep Hours | Attendance | Marks |
| ----------- | ----------- | ---------- | ----- |
| 6           | 7           | 80         | 70    |
| 8           | 8           | 90         | 85    |

---

##  Installation

1. Clone the repository:

```bash
git clone https://github.com/saurav25bsa10125/VITyarthi_AIML_Project.git
```

2. Navigate to project folder:

```bash
cd VITyarthi_AIML_Project
```

3. Install required libraries:

```bash
pip install pandas numpy scikit-learn
```

---

##  How to Run

Run the model using:

```bash
python model.py
```

---

##  Project Structure

```
student-performance-project/
│
├── data.csv
├── model.py
├── README.md
```

---

##  Sample Output

Input:

* Study Hours: 6
* Sleep Hours: 7
* Attendance: 80

Output:

```
Predicted Marks: 72
```

---

##  Model Evaluation

The dataset is divided into training and testing sets using train-test split.
The model learns from training data and predicts results for new inputs.

---

##  Future Improvements

* Use a larger real-world dataset
* Add more features (diet, stress, etc.)
* Try advanced machine learning models
* Improve prediction accuracy

---

##  Learning Outcomes

* Understanding of supervised learning
* Data handling using pandas
* Model training using scikit-learn
* Basic prediction using machine learning

---

##  Author

* Name: Saurav Kumar
* Registration number: 25BSA10125
* Course: Fundamentals of AI and ML
* Project Type: BYOP (Bring Your Own Project)

---

##  Conclusion

This project demonstrates how machine learning can be used to predict student performance based on daily habits. It highlights the importance of data-driven insights in improving academic outcomes.
