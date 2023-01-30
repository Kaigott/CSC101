################## Helper Code Below -- don't delete! ##################


# Helper Code 1
bach_data = []
with open("Bachelors.txt", "r") as f:
    for num in f:
        num = float(num.strip())
        bach_data.append(num)
f.close()


# Helper Code 2
pop_data = []
with open("Population.txt", "r") as file:
    for value in file:
        value = float(value.strip())
        pop_data.append(value)
file.close()



# Helper Code 3
avg_income = []
with open("Income.txt", "r") as file:
    for value in file:
        value = float(value.strip())
        avg_income.append(value)
file.close()



# Helper Code 4
high_school_data = []
with open("HighSchool.txt", "r") as file:
    for value in file:
        value = float(value.strip())
        high_school_data.append(value)
file.close()


# Helper Code 5
poverty_data = []
with open("Poverty.txt", "r") as file:
    for value in file:
        value = float(value.strip())
        poverty_data.append(value)
file.close()

# TASK 1

# QUESTION 1.1
def percent_bachelors(bach_data, pop_data):
    '''
    This function takes the bachelor's and population data
    for each county and returns the percentage of people
    with a bachelors or higher across all counties
    '''


# QUESTION 1.2


def income_above_50k(avg_income):
    '''
    This function takes the average income of all counties
    and returns the percentage of counties with an income
    above $50,000
    '''

# ---------------------------------------------------------------------------------------------------- #


# TASK 2
def high_school_below_threshold(high_school_data, threshold):
    '''
    Try writing your own function descriptions!
    '''

# ---------------------------------------------------------------------------------------------------- #


# TASK 3
def bachelors_above_threshold(bach_data, threshold):
    '''
    Try writing your own function descriptions!
    '''


# ---------------------------------------------------------------------------------------------------- #


# TASK 4


def below_poverty_total(poverty_data, pop_data):
    '''Try writing your own function description!'''


# ---------------------------------------------------------------------------------------------------- #


# TASK 5
def percent_below_poverty(poverty_data, pop_data):
    '''Try writing your own function description!'''


# ---------------------------------------------------------------------------------------------------- #


# TASK 6
def education_vs_poverty(bach_data, poverty_data):
    '''Try writing your own function descriptions!'''

