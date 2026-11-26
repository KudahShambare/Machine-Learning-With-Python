import math as Math
dataset= [(1,3,1),(1,5,1),(0,3,1),(2,3,1),(-1,10,1),(1,-10,-1),(-1,-1,-1),(-1,0,-1),(-1,-3,-1),(-2,3,-1)]

x_values_pos = []
y_values_pos = []
x_values_neg = []
y_values_neg = []
for point in dataset:
    if(point[2] == 1):
        x_values_pos.append(point[0])
        y_values_pos.append(point[1])
    else:
        x_values_neg.append(point[0])
        y_values_neg.append(point[1])



### Get support vector

ranges = [{"axis":"x","min":min(x_values_pos),"max":max(x_values_pos),"class":1},
{"axis":"y","min":min(y_values_pos),"max":max(y_values_pos),"class":1},
{"axis":"x","min":min(x_values_neg),"max":max(x_values_neg),"class":-1},
{"axis":"y","min":min(y_values_neg),"max":max(y_values_neg),"class":-1},

]
print(ranges)
