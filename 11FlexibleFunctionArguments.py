# -- Write a function that accepts:
# - Any number of positional numeric arguments using *args.
# - Any number of keyword arguments using **kwargs.
# Requirements:
# 1. Calculate the sum of all positional numbers.
# 2. Calculate their average.
# 3. Return all keyword arguments as a dictionary.
# 4. Return the count of positional arguments. 

def analyze_data(*args, **kwargs):
    add=sum(args)
    avg=add/len(args) if args else 0
    
    return {
        "sum": add,
        "average": avg,
        "count": len(args),
        "metadata": kwargs
    }
data=analyze_data(name="Poorna",age=28)
print(data)