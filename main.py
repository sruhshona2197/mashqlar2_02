# 1-masla
sonlar = [-4, 5, -9, 0, 7]

natija = list(map(lambda x: abs(x), sonlar))

print(natija)


# 2-masla
sozlar = ["salom", "python", "dunyo"]

natija = list(map(lambda x: x[::-1], sozlar))

print(natija)


# 3-masla
def kubga_kotish(sonlar):
    return list(map(lambda x: x**3, sonlar))

nums = [1, 2, -3, 0, 4]
print(kubga_kotish(nums))



# 4-misol
numbers = [1, 2, 3, 4, 5, 6]

result = list(map(lambda x: "Juft" if x % 2 == 0 else "Toq", numbers))
print(result)



# 5-misol
a = [2, 4, 6]
b = [3, 5, 7]

result = list(map(lambda x, y: x * y, a, b))
print(result)
