# Imports the lists from Canvas
mission_names = ['Apollo 11', 'Challenger', 'Curiosity Rover', 'Viking 1', 'Mars Pathfinder', 'Hubble Telescope', 'Apollo 13']
mission_years = [1969, 1986, 2012, 1975, 1996, 1990, 1970]
mission_success = [True, False, True, True, True, True, False]

# Prints the mission_name counts
mission_count = 0
for i in mission_names:
    mission_count = mission_count + 1
print("Total number of missions:", mission_count)

# Prints the mission success counts that succeeds;excluding the fail
mission_success_count = 0
for result in mission_success:
    if result:
        mission_success_count = mission_success_count + 1
print("Number of successful missions:", mission_success_count)

# Computing the success rate
mission_success_count = sum(mission_success)
total_tests = len(mission_success)
success_rate = (mission_success_count / total_tests) * 100 #gives the rate in percentage
print(f"Success rate: {success_rate:.2f}%") # .2f -> formatting to a decimal with two points in the f-string


# Prints the names of the mission before the year 2000.
print("Mission launched before the year 2000:")
for i in range(len(mission_names)): #goes through each index 0 to 7
    if mission_years[i] < 2000: #includes years before 2000
        print("-", mission_names[i])


#Algorithm
"""
1. Imports mission_success, mission_years, and mission_names lists from Canvas
2. Created my first for loops for mission_names by counting how many mission names are in the list
3. Created my second for loops for mission_success and counts how many successful missions are there
4. Created a success rate for all missions by finding the sum of the mission success and dividing by the total tests multiplied by 100.
Then I round it by two decimal points or .2f.
5. Created my third for loops using len and prints and lists the missions that launched in the years before 2000. I

"""

#Steps
"""
1. Implement the Analysis
    a. Use a for loop to interate through the list of missions.
    b. Count the total number of missions.
    c. Count the number of successful missions.
    d. Identify and list all missions launched before the year 2000
2. Output the Results:
    a. Print the total number of missions.
    b. Print the number of successful missions. 
    c. Print the success rate as a percentage.
    d. Print the names of the missions launched before the year 2000
"""