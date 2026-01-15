# Kazue
Repo ini mengandung skrip python untuk inference fuzzy logic dengan menggunakan metode Tsukamoto. Tidak ada dependency dari skrip `kazue.py`. Silakan langsung jalankan dengan `python3 kazue.py`.

Adapun untuk mengedit aturan atau variabel dari fuzzy logic-nya, silakan langsung di dalam file skripnya.

```py
# Variabel input. Bisa lebih dari satu. Variabel ini dideklarasikan di "variables" di bawah.
input_variables = {
    "mood": 20,
}

# Variabel (hue, brightness, mood), himpunan (oranye, biru), 
# semesta pembicaraan (0 (min), 255 (max)) fungsi keanggotan (linear, invers linear)
variables = [
    ["hue", "oranye", 0, 255, "linear"],
    ["hue", "biru", 0, 255, "r-linear"],
    ["brightness", "terang", 0, 255, "linear"],
    ["brightness", "gelap", 0, 255, "r-linear"],
    ["mood", "senang", 1, 100, "linear"],
    ["mood", "sedih", 1, 100, "r-linear"]
]

# Rule atau aturan. Elemen pertama adalah kondisi dan elemen kedua adalah hasil.
# Misal: If sedih maka biru dapat diekspresikan sebagai [["sedih"], "biru"]
# Atau: If sedih and biru maka terang dapat diekspresikan sebagai [["sedih", "AND", "biru"], "terang"]
# Dan untuk kondisi lebih dari satu, nested list dapat digunakan: [["sedih", "AND", ["biru", "OR", "terang"]], "result"]
rules = [
    [["sedih"], "biru"],
    [["sedih"], "gelap"],
    [["senang"], "oranye"],
    [["senang"], "terang"],
]
```
