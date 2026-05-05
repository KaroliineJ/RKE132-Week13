from animal import Animal, Cat, Dog

my_cat = Cat("Garfield")
my_dog = Dog("Pontu")
neighbours_dog = Dog("Chappy")

my_dog.dog_sees(neighbours_dog)
my_dog.dog_sees(my_cat)

my_cat.cat_sees(my_dog)

