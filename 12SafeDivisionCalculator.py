# Requirements:
# 1. Divide a by b.
# 2. Handle division by zero.
# 3. Handle invalid input types.
# 4. Return the result when successful.
# 5. Return a meaningful error message when unsuccessful.

def safe_divide(a, b):
    # bool is a subclass of int so if isinstance(a, bool) required
    if isinstance(a,bool) or not isinstance(a, (int, float)):
        return "Error: Invalid input type"

    if isinstance(a,bool) or not isinstance(b, (int, float)):
        return "Error: Invalid input type"
    
    try:
        res=a/b
        return res
    
    except ZeroDivisionError:
        return 'Error: Cannot divide by zero'

    finally:
        print("Execution completed")
    
#data=safe_divide(10,"2")
#print(data)

#print(safe_divide(10, 0))
print(safe_divide(10,2))