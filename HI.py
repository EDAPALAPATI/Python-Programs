'''#Program to illustrate the use of slice operation
#to retrieve values stored in tuple
Tup1 = (1,2,3,4,5,6,7,8,9,10)
print("Tup1[3:6]=",Tup1[3:6])
print("Tup1[:8]=",Tup1[:8])
print("Tup1[4:]=",Tup1[4:])
print("Tup1[:]=",Tup1[:])'''

'''#Program to extract value from a tuple
Tup1 = (1,2,3,4,5)
Tup2 = (6,7,8,9,10)
Tup3 = Tup1 + Tup2
print(Tup3)'''

'''#Program to illustrate that tuples are immutable
Tup1 = (1,2,3,4,5)
#del Tup1[3]
Tup1[2]=59
print(Tup1)'''

'''#Program to delete a tuple
Tup1 = (1,2,3,4,5)
del Tup1
print(Tup1)'''

#basic tuple operations
#print((1,2,3)+[4,5,6)])
#print(('Good ')*5)
#Tup1 = (1,2,3,4,5)
#Tup2 = (1,2,3,4,5)
#print(Tup1 < Tup2)
#print(max(1,3,0,8,2,9))

#Program to print the location at which an element is present
#in the list using the index()method
'''students = ("Ram", "Laxman", "Sravan", "Anjan")
index = students.index("Sravan")
print("Sravan present at location:",index)
index = students.index("Isha")
print("Isha is present at location:",index)'''

#counting the elements with count() method
#The count method is used to return the number of elements with
#a specific value in a tuple
#program to count the number of times letter 'x' appears in the
#specified string
#tup = "abcdxxxabcdxxxabcdxxx"
#print("x appears ",tup.count('x'), "times in", tup)

#variable length arugment tuples
#program to manipulate values with variable length arguments
'''def display(*args):
    print(args)
Tup = (1,2,3,4,5,6)
Tup1 = (45,98)
Tup2 = ('a','b','c')
display(Tup)#function call
display(Tup1)
display(Tup2)'''

#The zip() function
#zip() is built-in function that takes two or more sequences and
#"Zips" them into a list of tuples.  The tuple thus, formed has
#one element from each sequence.
#program to show the use of zip()function
'''Tup = (1,2,3,4,5)#tuple
list1 = ['a','b','c','d','e','f']#list
print(list((zip(Tup,list1))))'''

#program to use zip() function in variable length sequences
'''Tup = (1,2,3)
List1 = ['a','b','c','d','e']
print(list(zip(Tup,List1)))'''

'''#program to print elements in a tuple using for loop
Tup = ((1,'a'),(2,'b'),(3,'c'))
for a,b in Tup:
    print(a,b)'''



'''# NAIVE BAYES PROGRAM OUTPUT OCCURED
from sklearn.datasets import make_classification
X, y = make_classification(
    n_features=6,
    n_classes=3,
    n_samples=800,
    n_informative=2,
    random_state=1,
    n_clusters_per_class=1,
)
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=125
)
from sklearn.naive_bayes import GaussianNB

# Build a Gaussian Classifier
model = GaussianNB()

# Model training
model.fit(X_train, y_train)

# Predict Output
predicted = model.predict([X_test[6]])

print("Actual Value:", y_test[6])
print("Predicted Value:", predicted[0])
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    f1_score,
)

y_pred = model.predict(X_test)
accuray = accuracy_score(y_pred, y_test)
f1 = f1_score(y_pred, y_test, average="weighted")

print("Accuracy:", accuray*100)
print("F1 Score:", f1*100)'''








'''#SVM
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

# Load sample dataset (iris dataset)
iris = datasets.load_iris()
X = iris.data
y = iris.target

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Standardize features by removing the mean and scaling to unit variance
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# Initialize SVM classifier
svm_classifier = SVC(kernel='linear', random_state=42)

# Train SVM classifier
svm_classifier.fit(X_train, y_train)

# Predict on the test set
y_pred = svm_classifier.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))'''

'''#NAIVE BAYES Classifier using predefined class
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

class NaiveBayesClassifier:
    def __init__(self):
        self.vectorizer = CountVectorizer()
        self.model = MultinomialNB()

    def train(self, X_train, y_train):
        X_train_counts = self.vectorizer.fit_transform(X_train)
        self.model.fit(X_train_counts, y_train)

    def predict(self, X_test):
        X_test_counts = self.vectorizer.transform(X_test)
        return self.model.predict(X_test_counts)

# Example usage
if __name__ == "__main__":
    # Example data
    X_train = ["I love this sandwich.", "This is an amazing place!",
               "I feel very good about these beers.", "This is my best work.",
               "What an awesome view", "I do not like this restaurant",
               "I am tired of this stuff.", "I can't deal with this", "He is my sworn enemy!"]
    y_train = [1, 1, 1, 1, 1, 0, 0, 0, 0]  # 1 for positive sentiment, 0 for negative sentiment

    X_test = ["The beer was good.", "I do not enjoy my job", "I ain't feeling dandy today",
              "I feel amazing!", "Gary is a friend of mine.", "I can't believe I'm doing this."]

    # Initialize and train the classifier
    classifier = NaiveBayesClassifier()
    classifier.train(X_train, y_train)

    # Make predictions
    predictions = classifier.predict(X_test)

    # Print predictions
    for i, text in enumerate(X_test):
        print(f"Text: '{text}' --> Predicted sentiment: {'Positive' if predictions[i] == 1 else 'Negative'}")'''




'''arr=[1,2,3,4,5];
print("elements of the given array");
for i in range(0,len(arr)):
    print(arr[i])
    print(type(i))

list1 = [1,5,"sravan_kumar",20.05]
print(list1)
print(type(list1))
   
Days =set(["MONDAY","TUESDAY","WEDNESDAY","THURSDAY","FRIDAY","SATURDAY","SUNDAY"])
print(Days)
print(type(Days))

Employee = {"NAME":"SRAVAN","AGE":19,"SALARY":100000,"COMPANY":"MATHWORKS"}
print(Employee)
print(type(Employee))

def f(x):
  d=0
  while x > 1:
    (x,d) = (x/2,d+1)
  return(d)'''






'''#LINEAR REGRESSION
x = [1,2,3,4,5]
y = [2,4,5,4,5]
x1=sum(x)/len(x)
y1=sum(y)/len(y)                    
print("mean of x=",x1)
print("mean of y=",y1)
numerator=0
denominator=0
for i in range(len(x)):
    numerator+=(x[i]-x1)*(y[i]-y1)
    denominator+=(x[i]-x1)**2
    b1=numerator/denominator
    print("the equationof a line:'y=b1x+b2'")
    print("b1=(x-x1)(y-y1)/x-x1^2")
    print("bl=",b1)
    print("b2=y-b1x")
    b2=y1-b1*x1
    print("b2=",b2)
    print("therefore equation of line is y=0.6x+2.2")
    x_p=6
    y_p=(0.6*x_p)+2.2
    print("for independent variable x=6")
    print("the predicted value of dependent variable y=",y_p)'''


'''#Logistic Regesssion by me output occur
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
data=load_breast_cancer()
x,y=data.data,data.target
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.20,random_state=23)
clf=LogisticRegression(random_state=0,solver='liblinear')
clf.fit(x_train,y_train)
y_pred=clf.predict(x_test)
acc=accuracy_score(y_test,y_pred)
print("Model Accuracy(in%):",acc*100)'''

'''#LINEAR REGRESSION
x = [1,2,3,4,5]
y = [2,4,5,4,5]
x1=sum(x)/len(x)
y1=sum(y)/len(y)                    
print("mean of x=",x1)
print("mean of y=",y1)
numerator=0
denominator=0
for i in range(len(x)):
    numerator+=(x[i]-x1)*(y[i]-y1)
    denominator+=(x[i]-x1)**2
    b1=numerator/denominator
    print("the equationof a line:'y=b1x+b2'")
    print("b1=(x-x1)(y-y1)/x-x1^2")
    print("bl=",b1)
    print("b2=y-b1x")
    b2=y1-b1*x1
    print("b2=",b2)
    print("therefore equation of line is y=0.6x+2.2")
    x_p=6
    y_p=(0.6*x_p)+2.2
    print("for independent variable x=6")
    print("the predicted value of dependent variable y=",y_p)'''
'''
from sklearn.datasets import make_classification
X, y = make_classification(
    n_features=6,
    n_classes=3,
    n_samples=800,
    n_informative=2,
    random_state=1,
    n_clusters_per_class=1,
)
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=125
)
from sklearn.naive_bayes import GaussianNB

# Build a Gaussian Classifier
model = GaussianNB()

# Model training
model.fit(X_train, y_train)

# Predict Output
predicted = model.predict([X_test[6]])

print("Actual Value:", y_test[6])
print("Predicted Value:", predicted[0])
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    f1_score,
)

y_pred = model.predict(X_test)
accuray = accuracy_score(y_pred, y_test)
f1 = f1_score(y_pred, y_test, average="weighted")

print("Accuracy:", accuray)
print("F1 Score:", f1)
'''





'''
# DECISION TREE ONLY ACCURACY
# Importing necessary libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create a decision tree classifier
clf = DecisionTreeClassifier()

# Train the classifier
clf.fit(X_train, y_train)

# Make predictions on the test set
y_pred = clf.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy*100)

'''






'''
#decision tree for accuracy and precision
# Importing necessary libraries
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score

# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create a decision tree classifier
clf = DecisionTreeClassifier()

# Train the classifier
clf.fit(X_train, y_train)

# Make predictions on the test set
y_pred = clf.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

# Calculate precision
precision = precision_score(y_test, y_pred, average='weighted')

print("Accuracy:", accuracy)
print("Precision:", precision)'''



'''

#KNN

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score

# Load dataset
iris = load_iris()
X = iris.data[:, :2]  # considering only the first two features for visualization
y = iris.target

# Split dataset into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Initialize KNN classifier
k = 3  # Number of neighbors to consider
knn_classifier = KNeighborsClassifier(n_neighbors=k)

# Train the classifier
knn_classifier.fit(X_train, y_train)

# Make predictions on the test set
y_pred = knn_classifier.predict(X_test)

# Evaluate accuracy
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, average='weighted')
print("Accuracy:", accuracy)
print("Precision:", precision)

# Plot decision boundaries
h = 0.02  # Step size in the mesh
x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, h),
                     np.arange(y_min, y_max, h))

cmap_light = ListedColormap(['#FFAAAA', '#AAFFAA', '#AAAAFF'])
cmap_bold = ListedColormap(['#FF0000', '#00FF00', '#0000FF'])

Z = knn_classifier.predict(np.c_[xx.ravel(), yy.ravel()])

# Put the result into a color plot
Z = Z.reshape(xx.shape)
plt.figure()
plt.pcolormesh(xx, yy, Z, cmap=cmap_light)

# Plot also the training points
plt.scatter(X[:, 0], X[:, 1], c=y, cmap=cmap_bold, edgecolor='k', s=20)
plt.xlim(xx.min(), xx.max())
plt.ylim(yy.min(), yy.max())
plt.title("3-Class classification (k = %i)" % k)
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')

plt.show()
'''

'''
#confusion matrix
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split dataset into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Feature scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Initialize KNN classifier
k = 3  # Number of neighbors to consider
knn_classifier = KNeighborsClassifier(n_neighbors=k)

# Train the classifier
knn_classifier.fit(X_train, y_train)

# Make predictions on the test set
y_pred = knn_classifier.predict(X_test)

# Compute confusion matrix
conf_matrix = confusion_matrix(y_test, y_pred)

# Compute accuracy
accuracy = accuracy_score(y_test, y_pred)

# Compute precision
precision = precision_score(y_test, y_pred, average='weighted')

# Plot confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, cmap='Blues', fmt='g', xticklabels=iris.target_names, yticklabels=iris.target_names)
plt.xlabel('Predicted labels')
plt.ylabel('True labels')
plt.title('Confusion Matrix')
plt.show()

print("Accuracy:", accuracy*100)
print("Precision:", precision*100)

'''



'''
#DECISION TREE
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, precision_score
from sklearn.tree import plot_tree

# Load dataset
iris = load_iris()
X = iris.data
y = iris.target

# Split dataset into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Initialize Decision Tree Classifier
decision_tree = DecisionTreeClassifier(random_state=42)

# Train the classifier
decision_tree.fit(X_train, y_train)

# Make predictions on the test set
y_pred = decision_tree.predict(X_test)

# Compute accuracy
accuracy = accuracy_score(y_test, y_pred)

# Compute precision
precision = precision_score(y_test, y_pred, average='weighted')

# Plot Decision Tree
plt.figure(figsize=(20,10))
plot_tree(decision_tree, feature_names=iris.feature_names, class_names=iris.target_names, filled=True)
plt.show()

print("Accuracy:", accuracy*100)
print("Precision:", precision*100)


'''

'''
#My Decision Tree
# Importing required libraries
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Loading the iris dataset
iris = datasets.load_iris()
X = iris.data
y = iris.target

# Splitting the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Creating decision tree classifier
clf = DecisionTreeClassifier()

# Training the classifier
clf.fit(X_train, y_train)

# Making predictions on the testing set
y_pred = clf.predict(X_test)

# Calculating accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# Plotting the decision tree
plt.figure(figsize=(12, 8))
plot_tree(clf, feature_names=iris.feature_names, class_names=iris.target_names, filled=True)
plt.show()
'''
'''
# RANDOM FOREST

# Importing necessary libraries
import matplotlib.pyplot as plt
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score

# Load the iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# Splitting the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Creating a Random Forest classifier
rf_classifier = RandomForestClassifier(n_estimators=100, random_state=42)

# Training the classifier
rf_classifier.fit(X_train, y_train)

# Making predictions on the testing set
predictions = rf_classifier.predict(X_test)

# Calculating accuracy
accuracy = accuracy_score(y_test, predictions)
print("Accuracy:", accuracy)

# Plotting feature importances
importances = rf_classifier.feature_importances_
indices = np.argsort(importances)[::-1]

plt.figure()
plt.title("Feature Importances")
plt.bar(range(X.shape[1]), importances[indices], color="r", align="center")
plt.xticks(range(X.shape[1]), indices)
plt.xlim([-1, X.shape[1]])
plt.xlabel("Feature")
plt.ylabel("Importance")
plt.show()
'''
'''
#SVM
import numpy as np
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error

# Load the Linnerud dataset
linnerud = datasets.load_linnerud()

# Selecting the feature (exercise variables) and target (physiological variable) of interest
X = linnerud.data[:, :3]  # Exercise variables: Chins, Situps, Jumps
y = linnerud.target[:, 0]  # Physiological variable: Weight

# Split dataset into train and test sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Initialize SVM regressor
svm_regressor = SVR(kernel='linear')

# Train the model on the training set
svm_regressor.fit(X_train, y_train)

# Predict on the test set
y_pred = svm_regressor.predict(X_test)

# Calculate Mean Squared Error
mse = mean_squared_error(y_test, y_pred)
print("Mean Squared Error:", mse)

# Plotting true vs predicted values
plt.scatter(y_test, y_pred)
plt.xlabel('True Values')
plt.ylabel('Predictions')
plt.title('True vs Predicted values')
plt.show()
'''

'''
#LINEAR REGRESSION  WITH MULTI VARIABLE
import numpy as np
import matplotlib.pyplot as plt
from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, accuracy_score

# Load the iris dataset
iris = datasets.load_iris()
X = iris.data  # Features
y = iris.target  # Target variable

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create a linear regression model
model = LinearRegression()

# Fit the model to the training data
model.fit(X_train, y_train)

# Predict on the testing data
y_pred = model.predict(X_test)

# Convert predicted values to class labels
y_pred_labels = np.round(y_pred).astype(int)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred_labels)

# Print the coefficients
print('Coefficients:', model.coef_)

# Print the intercept
print('Intercept:', model.intercept_)

# Print the mean squared error
print('Mean Squared Error:', mean_squared_error(y_test, y_pred))

# Print the accuracy
print('Accuracy:', accuracy)

# Plot actual vs predicted values
plt.scatter(y_test, y_pred_labels)
plt.xlabel('Actual')
plt.ylabel('Predicted')
plt.title('Actual vs Predicted (Iris dataset)')
plt.show()
'''

'''
# ADA BOOST CLASSIFIER 
import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import AdaBoostClassifier 
from sklearn.datasets import make_classification 
from sklearn.model_selection import train_test_split 
from sklearn.metrics import accuracy_score 
from sklearn.decomposition import PCA

# Generating a synthetic dataset for demonstration 
X, y = make_classification(n_samples=1000, n_features=20, random_state=42) 

# Splitting the dataset into training and testing sets 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) 

# Apply PCA to reduce dimensionality for visualization
pca = PCA(n_components=2)
X_train_pca = pca.fit_transform(X_train)

# Creating an AdaBoost classifier 
adaboost_clf = AdaBoostClassifier(n_estimators=50, random_state=42) 

# Training the AdaBoost classifier 
adaboost_clf.fit(X_train_pca, y_train) 

# Making predictions on the testing set 
X_test_pca = pca.transform(X_test)
y_pred = adaboost_clf.predict(X_test_pca) 

# Calculating the accuracy of the AdaBoost classifier 
accuracy = accuracy_score(y_test, y_pred) 
print("Accuracy of AdaBoost classifier:", accuracy)

# Plotting the decision boundary
x_min, x_max = X_train_pca[:, 0].min() - 1, X_train_pca[:, 0].max() + 1
y_min, y_max = X_train_pca[:, 1].min() - 1, X_train_pca[:, 1].max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.1),
                     np.arange(y_min, y_max, 0.1))
Z = adaboost_clf.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

plt.contourf(xx, yy, Z, alpha=0.8)
plt.scatter(X_train_pca[:, 0], X_train_pca[:, 1], c=y_train, s=20, edgecolor='k')
plt.title('Decision Boundary of AdaBoost Classifier (PCA-reduced)')
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.colorbar()
plt.show()
'''
'''
import pandas as pd

# Load the Iris dataset from CSV
iris_path = r"C:\Users\edapa\OneDrive\Documents\iris_dataset.csv"  # Update with the path to your Iris dataset CSV file
output_path = "filtered_iris.csv"  # Output path for the filtered dataset

# Read the Iris dataset into a DataFrame
iris_df = pd.read_csv(iris_path)

# Display the first few rows of the dataset
print("Original Iris Dataset:")
print(iris_df.head())

# Filter the dataset to keep only rows where the species is 'setosa'
filtered_iris_df = iris_df[iris_df['species'] == 'setosa']

# Display the filtered dataset
print("\nFiltered Iris Dataset (only 'setosa' species):")
print(filtered_iris_df.head())

# Save the filtered dataset to a new CSV file
filtered_iris_df.to_csv(output_path, index=False)

print("\nFiltered Iris dataset has been saved to:", output_path)
'''

