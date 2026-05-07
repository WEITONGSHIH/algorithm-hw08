import random
import time

N = 1_000_000
MAX_VALUE = 65535

print("Generating random data...")
data = [random.randint(0, MAX_VALUE) for _ in range(N)]


# =========================
# Counting Sort
# =========================
def counting_sort(arr, k):
    count = [0] * (k + 1)

    for num in arr:
        count[num] += 1

    for i in range(1, k + 1):
        count[i] += count[i - 1]

    output = [0] * len(arr)

    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i]] - 1] = arr[i]
        count[arr[i]] -= 1

    return output


# =========================
# Radix Sort (8-bit digit)
# =========================
def counting_sort_digit(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 256

    for num in arr:
        index = (num >> exp) & 255
        count[index] += 1

    for i in range(1, 256):
        count[i] += count[i - 1]

    for i in range(n - 1, -1, -1):
        index = (arr[i] >> exp) & 255
        output[count[index] - 1] = arr[i]
        count[index] -= 1

    return output


def radix_sort(arr):
    result = arr[:]

    for exp in [0, 8, 16, 24]:
        result = counting_sort_digit(result, exp)

    return result


# =========================
# Python built-in sorted()
# =========================
print("\nTesting Python sorted()...")
start = time.time()
python_sorted = sorted(data)
end = time.time()
print(f"Python sorted() time: {end - start:.4f} seconds")


# =========================
print("Radix Sort correct:", python_sorted == radix_sorted)
