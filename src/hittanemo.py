n = int(input())
f = [input() for _ in range(n)]
try:
    print(f.index("nemo") + 1)
except:
    print("hittade inte nemo :(")
