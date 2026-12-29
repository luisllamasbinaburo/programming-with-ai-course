# project/tests.py
from cart import total

result = total([10, 5])
assert result == 15, f"cart.total([10, 5]) returns {result}, expected 15"
print("Tests passed")
