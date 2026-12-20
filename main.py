from decimal import*
from re import*
print(f"{sum(map(Decimal,findall(r'took=\s*([-+]?\d*\.?\d+)\s*ms',open(0).read())+['0'])).normalize():f}")
