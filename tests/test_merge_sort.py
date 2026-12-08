import random
from src.data_loader import load_close_prices
from src.merge_sort import mergeSortIteratif, mergeSortRekursif

# memastikan kedua versi merge sort mengurutkan seluruh close price AAPL dengan benar (dibandingkan dengan sorted() bawaan Python)
def test_sort_aapl():
    prices = load_close_prices()
    a = prices.copy(); mergeSortIteratif(a)
    b = prices.copy(); mergeSortRekursif(b)
    assert a == b == sorted(prices)

# memastikan kedua versi benar pada kasus khusus: array kosong, 1 elemen, 2 elemen, duplikat, dan ukuran bukan pangkat 2
def test_edge_cases():
    for data in [[], [1], [2, 1], [3, 3, 1], random.sample(range(1000), 777)]:
        a = data.copy(); mergeSortIteratif(a)
        b = data.copy(); mergeSortRekursif(b)
        assert a == b == sorted(data)
