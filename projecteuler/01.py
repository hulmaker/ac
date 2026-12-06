print(sum(i for i in range(1000) if i % 3 == 0 or i % 5 == 0))
print(sum(set(range(3, 1000, 3)) | set(range(5, 1000, 5))))
