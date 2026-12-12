from pricing.invoice import Line, checkout
from pricing.discounts import Sale, Coupon

assert checkout([Line(100, 2)], [Sale(10), Coupon(20)]) == 160
assert checkout([Line(20, 1)], [Coupon(25)]) == 0
