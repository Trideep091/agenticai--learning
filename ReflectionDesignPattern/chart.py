import matplotlib.pyplot as plt
months=["Jan","Feb","Mar","Apr"]
store_a = [120,135,150,160]
store_b=[100,140,130,170]
x=range(len(months))

plt.bar([i-0.2 for i in x], store_a, width=0.4, label="Store A")
# [i-0.2 for i in x] this shifts the Store A bar towards left
# width=0.4 = defines the width of each bar
plt.bar([i+0.2 for i in x], store_b, width=0.4, label="Store B")
# [i+0.2 for i in x] this shifts the Store B bar towards right 
plt.xticks(list(x),months)
# plt.xticks(positions, labels) - default one
# this particular thing displays the labels on X axis of the charts.
# it access the positions by list(x) and which month to display is decided by labels in plt.xticks(positions, labels)
plt.ylabel("Sales (₹ thousand)")
# this displays the Y axis labelling
plt.title("Monthly sales: Store A vs Store B")
plt.legend()
# it displays a legend that identidies what each color or pattern in the chart represent for better understanding
plt.savefig("sales_chat.png")
# saves the chart in png format
