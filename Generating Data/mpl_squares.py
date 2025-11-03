import matplotlib.pyplot as plt

# squares = [1, 2, 4, 9, 16, 25]
# # .subplots can generate one or more plots in the same figure
# # here fig give the blank page and ax draw values on that page
# fig, ax = plt.subplots() # ax varaible represent the single plot in the figure i.e it represent the values in g
# ax.plot(squares)
# plt.show()

#  Changing the Label Type and Line Thickness
# NOTE that the lenght of x and y values should be same

values = [0,1, 2, 3, 4, 5]
squares = [0,1,4,9,16,25]
plt.style.use('classic')  # it is a builtin function that will change the themes of the graph the themes 
# check by the print statement print(plt.style.available)

fig, ax = plt.subplots()
ax.scatter(2, 4, s= 200) # scatter highlight the specific value as a point and s represent the size

ax.plot(values, squares, linewidth = 3) # graph line width 
# set chart title and lable title
ax.set_title("SQUARES", fontsize = 24) # title of the graph
ax.set_xlabel("Values", fontsize = 14) # x- axis name
ax.set_ylabel("Squares", fontsize = 14) # y - axis name

# here tick represents the number that are on x-y axis # set size of ticklabels 
ax.tick_params(axis= "both", which = 'major' , labelsize = 14) 
plt.show()


