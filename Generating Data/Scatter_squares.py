import matplotlib.pyplot as plt

# x_values = [1,2,3,4,5]
# y_values = [1,4,9,16,25]

# plt.style.use('seaborn-v0_8')
# fig, ax = plt.subplots()
# ax.scatter(x_values, y_values)

# ax.set_title("SQUARES", fontsize = 24) # title of the graph
# ax.set_xlabel("Values", fontsize = 14) # x- axis name
# ax.set_ylabel("Squares", fontsize = 14) # y - axis name

# ax.tick_params(axis= "both", which = 'major' , labelsize = 14) 
# plt.show()

# USING LOOP IN THE SCATTER FUNTION

x_values = range(1,1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots()

# colorlmap is a gradient that allows to use gradient in ascending and descnding order
ax.scatter(x_values, y_values, c = y_values, cmap=plt.cm.Blues, s= 10)
 # we use c= to use any color here we can also put rgb value using only c= and put rgb color in it terminal
 # give warning to avoid this we use full form color instead 'c'

ax.set_title("SQUARES", fontsize = 24) # title of the graph
ax.set_xlabel("Values", fontsize = 14) # x- axis name
ax.set_ylabel("Squares", fontsize = 14) # y - axis name

ax.axis([0, 1100, 0, 1100000]) # set the range of each axis first x-axis then y-axis

ax.tick_params(axis= "both", which = 'major' , labelsize = 14) 
# plt.show()

#Saving Your Plots Automatically In the computer
plt.savefig('squares_plot.png', bbox_inches='tight') # it will only graph when the plt.show is replace by it
# first argument is the file name and format
# the second argument give the space around the graph
