# 
from decimal import Decimal          # bring the Decimal tool into your file

a = Decimal("0.1")                   # give it TEXT in quotes, not a float
b = Decimal("0.2")
print(a + b)                         # 0.3
print(a + b == Decimal("0.3"))       # Truea

a=0.1
print(a)
print(Decimal("0.1") + Decimal("0.2")==Decimal ("0.3"))
