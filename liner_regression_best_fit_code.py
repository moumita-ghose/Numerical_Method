import matplotlib.pyplot as plt

x, y = [1,2,3,4], [50,60,70,80]
n = 4

sum_x, sum_y = sum(x), sum(y)
sum_xy = sum(x[i]*y[i] for i in range(n))
sum_x2 = sum(x[i]**2 for i in range(n))

x_bar, y_bar = sum_x/n, sum_y/n
a1 = (sum_xy - n*x_bar*y_bar) / (sum_x2 - n*x_bar**2)
a0 = y_bar - a1*x_bar
print("The Equation is : ")
print(f'y = {a0} + {a1}x')

plt.scatter(x, y, color='red')
plt.plot([0,5], [a0, a0 + a1*5], color='blue')
plt.xlabel('Hours')
plt.ylabel('Score')
plt.title('Linear Regression')
plt.show()