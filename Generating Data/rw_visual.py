import matplotlib.pyplot as plt
from random_walks import RandomWalk

while True:
    rw = RandomWalk()
    rw.fill_walk()

    # plot the point in the walk
    plt.style.use('classic')
    fig, ax = plt.subplots(figsize=(10,6), dpi = 128)
    point_numbers = range(rw.num_points)
    ax.scatter(rw.x_values, rw.y_values, s = 1, c = point_numbers, cmap= plt.cm.Blues, 
               edgecolors= 'none')
    
    # Emphasizes the first and last point of the graph
    ax.scatter(0,0, c= 'green', edgecolors='none', s= 100)
    ax.scatter(rw.x_values[-1], rw.y_values[-1], c= 'red', s= 100, edgecolors= 'none')
    
    # remove the aaxis
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    
    # to show random points in the form of line
    # plt.plot(rw.x_values, rw.y_values)
    
    plt.show()

    keep_running = input("Make another walk (y/n)? : ")
    if keep_running == 'n':
        break
    