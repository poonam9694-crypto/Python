class A:
    def __init__(self):
        print("Ponam Awasthi ")
    def m1(self):
        print("class A")
class B(A):
    def m2(self):
        print("Class B")
class C(B):
    def m3(self):
        print("Class D")
class D(C):
    def m4(self):
        print("Class D")
obj=D()
obj.m4()
obj.m1()
obj.m2()
obj.m3()
