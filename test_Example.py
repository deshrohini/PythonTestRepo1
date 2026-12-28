# function to test
def add(a,b):
  return a+b

# Test Function (must start with test_)
def test_add():
  assert add(2,3) == 5
  assert add(-1, 1) == 0
