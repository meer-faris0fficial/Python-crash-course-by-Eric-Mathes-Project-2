from die import Die

# Plotting histogram
from plotly.graph_objs import Bar, Layout
from plotly import offline

# Create two die
die_1 = Die()
die_2 = Die(10)

# Make some roll and store result in a list
results = []
for roll_no in range(50_000):
    result = die_1.roll() + die_2.roll()
    results.append(result)
    
# Analyze the result
frequencies = []
max_result = die_1.num_sides + die_2.num_sides
for value in range(2, max_result + 1):
    frequency = results.count(value)
    frequencies.append(frequency)
    
# visualize the result
x_values = list(range(2, max_result + 1))
data = [Bar(x=x_values, y=frequencies)]

x_axis_config = {'title' : 'Result', 'dtick' : 1 }
y_axis_config = {'title' : 'Frequency of Result'}
    
my_layout = Layout(title= 'Result of rolling two dies 1000 times',
                   xaxis= x_axis_config, yaxis= y_axis_config)
offline.plot({'data' : data, 'layout' : my_layout}, filename= 'd6_d6.html')


# Taking average of the numbers of the die    
sum = sum(frequencies)
average = sum/len(frequencies)
# print(f"The average at which the numbers appers is: {average}")

# print(frequencies)    
# print(results)