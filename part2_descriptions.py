class TypedTensor:
    def __init__(self, dtype):
        self.dtype = dtype 
        self.name = None
    
    def __setname__(self, owner, name):
        self.name = name 
        print("Done")

ob1 = TypedTensor(dtype="float32")
ob1.__setname__(owner=None, name="ob1")
print(ob1.name)
