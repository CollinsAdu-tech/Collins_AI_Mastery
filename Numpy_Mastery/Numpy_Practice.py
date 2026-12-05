
import numpy as np

data = [1,2,3,4,5,6]

trans_data = np.array(data)

data_2 = trans_data + 2
data_3 = trans_data * 5
print(data_2)
print(data_3)


ran_data = np.zeros(5)
ran_data_1 = np.zeros(3)
ran_data_2 = np.zeros((3,3))
ran_data_3 = np.ones(6)
ran_data_4= np.ones((3,3))
ran_data_5= np.arange(0,20,2)
ran_data_6= np.eye(2,3)  
ran_data_7 = np.linspace(2,3,5)

print(ran_data)
print(ran_data_1)
print(ran_data_2)
print(ran_data_3)
print(ran_data_4)
print(ran_data_5)
print(ran_data_6)
print(ran_data_7)