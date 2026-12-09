#A NSR company  wants to find  out how many months  it will take to
#reach a certain revenue goal,based on its current monthly  growth rate .

current_revenue = 100000
target_revenue = 200000
monthly_growth_rate = 0.10
months = 0

while current_revenue < target_revenue :

    current_revenue = current_revenue + (current_revenue * monthly_growth_rate)
    #current_revenue += current_revenue * monthly_growth_rate

    months = months + 1
    #months += 1

    print(months, "month revenue is Rs.",round(current_revenue))


print("\nIt will take",months,"months to reach the target revenue of Rs.",round(current_revenue))
