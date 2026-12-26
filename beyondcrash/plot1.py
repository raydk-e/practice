import matplotlib.pyplot as plt
input =[1,2,3,4,5,6]
squares =[1,4,9,16,25,36]
plt.plot(input, squares, linewidth=5)
plt.xlabel("Number", fontsize =16)
plt.ylabel("Square of Number", fontsize =16)
plt.title("Squares", fontsize =22)
plt.tick_params(axis="both", labelsize=14)
plt.show()
