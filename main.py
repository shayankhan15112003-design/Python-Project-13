print("Enter Marks obtained in subjects:")
math = int(input("Maths :"))
english = int(input("English :"))
science = int(input("Science :"))
urdu = int(input("Urdu :"))

sum = math+english+science+urdu
print("Sum of Maths,English,Science and Urdu Were...", sum)

perc = (sum/400)*100

print(end="Percentage Mark = ")
print(perc)