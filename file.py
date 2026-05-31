class aa:
    def __new__(self):
        print('hello')

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"{name},{age}")
    def __del__(self):
        print('deleted!')

p = Person('jj', 21)
print(p)
del p # 객체 삭제 p 사라짐.

class Vector:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __str__(self): # 문자열로 반환가능.
        return f'Vector({self. x}, {self.y})'
    
    def __add__(self, other): # 두 객체의 값을 더함.
        return self.x + other.x, self.y + other.y
    
    def __eq__(self, other): # 두객체가 같은지 다른지 True False로 값 나옴.
        return self.x == other.x and self.y == other.y
    def __sizeof__(self):
        print(f'size')
    
v1 = Vector(1,2)
v2 = Vector(1,2)
v3 = Vector(2,3)
v4 = v1 + v3
print(v1)
print(v1 + v3)
print(v1 == v3)
print(v4)

import math
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    # 벡터의 크기(길이)를 구하는 절댓값 메서드
    def __abs__(self):
        return math.sqrt(self.x**2 + self.y**2)
        
    # 벡터의 방향을 반대로 뒤집는 메서드 (-v)
    def __neg__(self):
        return Vector2D(-self.x, -self.y)
    def __str__(self):
        return (f'{self.x},{self.y}')
    
v = Vector2D(3,4)

print(-v)