class Person:
    def __init__(self, name):
        self.name = name

    @property 
    def name(self):
        return self._name 


    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name must be a string!")

        if not value.strip():
            raise ValueError("Name cannot be empty!")

        self._name = value        

    def __str__(self):
        return f"Person: {self.name}"