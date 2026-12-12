from input import INPUT
from collections import Counter
import itertools

values = INPUT.splitlines()

count = Counter(values)

value = 1
for k,v in itertools.islice(reversed(count.most_common()), 3):
    value *= int(k)




if __name__ == "__main__":
    print(value)