'''arr=[1,2,3,4,5];
print("elements of the given array");
for i in range(0,len(arr)):
    print(arr[i])
    print(type(i))'''

'''list1 = [1,5,"sravan_kumar",20.05]
print(list1)
print(type(list1))'''
    
'''Days =set(["MONDAY","TUESDAY","WEDNESDAY","THURSDAY","FRIDAY","SATURDAY","SUNDAY"])
print(Days)
print(type(Days))'''

'''Employee = {"NAME":"SRAVAN","AGE":19,"SALARY":100000,"COMPANY":"MATHWORKS"}
print(Employee)
print(type(Employee))'''

'''def f(x):
  d=0
  while x > 1:
    (x,d) = (x/2,d+1)
  return(d)'''

'''import numpy as np import csv.
with open('data.csv','r')as f:reader=csv.reader(f)data=list(reader)'''

'''import csv

with open('iris.csv') as csvDataFile:
    csvReader = csv.reader(csvDataFile)
    for row in csvReader:
        print(row)'''

'''import csv'''
'''import numpy as np

# Load CSV file into a NumPy array
csv_data = np.genfromtxt('iris.csv', delimiter=',')

# Display the array
print(csv_iris)'''

'''import csv

# Open the CSV file for reading
with open('iris.csv', 'r') as file:
    # Create a CSV reader object
    csv_reader = csv.reader(file)
    
    # Convert CSV into a list of lists
    csv_data = list(csv_reader)

# Display the array
for row in csv_data:
    print(row)'''

'''import csv
with open('iris.csv', 'r') as file:
    csv_reader = csv.reader(file)
    csv_data = [[row[i] for i in range(len(row))] for row in csv_reader]
    print(csv_data)'''

'''#importing numpy as np
import numpy as np
arr=[] #creating the array
# using loadtxt()
arr = np.loadtxt("grades.csv",
                 delimiter=",", dtype=str)
print("the array is=")
#displaying our result.
print(arr)'''

'''import numpy as np

with open("iris.csv") as file_name:
    array = np.loadtxt(file_name, delimiter=",")

print(array)'''

'''open('iris. csv', 'rb')'''
'''import csv
open(iris.csv)'''

'''import pandas as pd
 
# File path of the CSV file
csv_file = 'path/to/your/file.csv'
 
# Read CSV file into a DataFrame
df = pd.read_csv(csv_file)
 
# Perform operations on the DataFrame
# ...
 
# Display the DataFrame
print(df.head())'''
'''
#find s algorithm
import pandas as pd
import numpy as np
#to read the data in csv file
data=pd.read_csv("data.csv")
print(data,"n")
#making an arrayof all the attributes
d=np.array(data)[:,:-1]
print("n the attributes are:",d)
#segragating the target that has positive ang negative examples
target=np.array(data[:,-1])
print("n target is:",target)
#training function to implement find S-algrothim
def train(c,t):
    for i, val in enumerate(t):
        if val == "yes":
            specific_hypothesis= c[i].copy()
            break
        for i, val in enumerate(c):
           if t[i] == "yes":
                if val[x] !=specific_hypothesis[x]:
                   specific_hypothesis[x]= '?'
                else:
                       pass

                       return specific_hypothesis
 #obtaining the final hypothesis
print("n The final hypothesis is:",train(d,target))'''


'''#find s- algorithm by using file path
import pandas as pd
filepath = r"C:/Users/student.SCAS/Desktop/SETS.csv"
data = pd.read_csv(filepath)
print(data)'''