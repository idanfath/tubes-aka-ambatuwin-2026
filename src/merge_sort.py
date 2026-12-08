
# menggabungkan arr[left..mid] dan arr[mid+1..right] yang sudah terurut menjadi satu bagian terurut (in-place)
def merge(arr, left, mid, right, key=lambda x: x):
    L = arr[left:mid + 1]
    R = arr[mid + 1:right + 1]
    i = j = 0
    k = left
    while i < len(L) and j < len(R):
        if key(L[i]) <= key(R[j]):
            arr[k] = L[i]; i += 1
        else:
            arr[k] = R[j]; j += 1
        k += 1
    while i < len(L):
        arr[k] = L[i]; i += 1; k += 1
    while j < len(R):
        arr[k] = R[j]; j += 1; k += 1

# merge sort bottom-up: gabungkan blok bersebelahan berukuran 1, 2, 4, ... sampai seluruh array terurut
def mergeSortIteratif(arr, key=lambda x: x):
    n = len(arr)
    size = 1
    while size < n:
        for left in range(0, n, 2 * size):
            mid = min(left + size - 1, n - 1)
            right = min(left + 2 * size - 1, n - 1)
            if mid < right:
                merge(arr, left, mid, right, key)
        size *= 2

# merge sort top-down: belah arr[left..right] jadi dua, urutkan tiap bagian secara rekursif, lalu gabungkan
def mergeSortRekursif(arr, key=lambda x: x, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    if left < right:
        mid = (left + right) // 2
        mergeSortRekursif(arr, key, left, mid)
        mergeSortRekursif(arr, key, mid + 1, right)
        merge(arr, left, mid, right, key)
