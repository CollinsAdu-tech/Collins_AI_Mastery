import numpy as np

'''
We are going to deal with descriptive statistics
1. mean = np.mean()
2. median = np.median()
3. maximum = np.max()
4. minimum = np.min()
5. range = np.ptp()
6. standard deviation = np.std()
7. variance = np.var()
'''

samp = np.array([50,50,60,60,70,70,75,80,90,95,100,]) #creating an array of students scores 

average = np.mean(samp)

median = np.median(samp)

max = np.max(samp)

min = np.min(samp)

range = np.ptp(samp)

standard_deviation = np.std(samp)

variance = np.std(samp)


print(f"The mean of the dataset: {samp} is {average}")
print("=============================================")
print(f"The median of the dataset:{samp} is {median}")
print("=============================================")
print(f"The maximum value of {samp} is {max}")
print("=============================================")
print(f"The minimum value of the dataset {samp} is {min}")
print("=============================================")
print(f"The range of the dataset:{samp} is {range}")
print("=============================================")
print(f"The standard deviation of thre dataset: {samp} is {standard_deviation}")
print("=============================================")
print(f"The variance of the dataset: {samp} is {variance}")
print("=============================================")

'''
In standard deviation, we have something called the Delta Degree of Freedom which is also known as the ddof. 
The ddof is subtracted from the "N" which represents the number of population we are working with. 
Bessel used N-ddof and set ddof to one to correct the N if the data was taken from a larger data set. 
Now If the population using represents the full population, then the ddof will be set to zero. 
'''

full_p = np.std(samp, ddof = 0)

extract_p = np.std(samp, ddof = 1)

print(f"The standard deviation for the whole population is {full_p}")
print("=============================================")
print(f"The standard deviation for the extracted population is {extract_p}")
print("=============================================")


#Working with percentiles

fifty_per = np.percentile(samp, 50) #Finding the fifyth percentile of the sample data

seventy_per = np.percentile(samp, 75) #Finding the seventyth percentile of the sample data
 
print(f"The fifty percentile of the dataset {samp} is {fifty_per}")
print("=============================================")
print(f"The seventy percentile of the dataset {samp} is {seventy_per}")
print("=============================================")


'''
When we want to generate random numbers for simulation and model training,
we can use the np.random.default_rng() as the engine and you attach either the 
integers() and random() and normal
The integers produces random integers
The random produces random decimals
The normal produces random distribution for your specified 
'''

rng = np.random.default_rng()

random_numbers = rng.integers(3,10,size = (2,10))

print(f"Generating some random numbers: {random_numbers}")




