a = [20, 50, 60, 30]
b = [4, 0, 6, 0]
c = []

for x, y in zip(a, b):
    try:
        res = x / y
        
        if isinstance(res, float) and res.is_integer():
            res = int(res)
        c.append(res)
    except Exception:
        c.append("Error")

print("Task 2:", c)  
