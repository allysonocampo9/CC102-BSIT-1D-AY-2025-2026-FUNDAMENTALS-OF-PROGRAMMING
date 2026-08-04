class profile:
    
    name = "Allyson D."
    age = 19           
    height = 5.9 
    color = "Purple"
    
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"height: {height}")
    print(f"favcolor: {color}")

print("-" * 1)

class Profile:
    def introduce(self):
        
        name = ('Allyson D.')
        age = ('19')      
        height = ('5.9')
        favcolor = ('Purple')
        print('My name is ' + name + '. I am ' + age + '. My height is ' + height + 'cm, and My favorite color is ' + favcolor + '.')
p = Profile()
p.introduce()

class Profile:
    def introduce(self):
        
        name = input('Allyson D.')
        age = input('19')      
        height = input('5.9')
        favcolor = input('Purple')
        print('My name is ' + name + '. I am ' + age + '. My height is ' + height + 'cm, and My favorite color is ' + favcolor + '.')
p = Profile()
p.introduce()

