class InstanceMethod:
    def __init__(self, name):
        self.name = name

    def say_hello(self):
        print(f"Salom, mening ismim {self.name}")

    @classmethod
    def class_method(cls):
        print("Bu klass metodidir")

    @staticmethod
    def static_method():
        print("Bu statik metodidir")

    @property
    def property(self):
        return self.name

    @property.setter
    def property(self, value):
        self.name = value

    @property.deleter
    def property(self):
        del self.name

obj = InstanceMethod("Ali")
obj.say_hello()
InstanceMethod.class_method()
InstanceMethod.static_method()
print(obj.property)
obj.property = "Vali"
print(obj.property)
del obj.property
try:
    print(obj.property)
except AttributeError:
    print("AttributeError: 'InstanceMethod' object has no attribute 'property'")
