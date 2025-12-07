import time
from pathlib import Path


# ---------- Алгоритм Кнута-Морріса-Пратта ----------

def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    if not pattern:
        return 0

    M = len(pattern)
    N = len(text)
    lps = compute_lps(pattern)

    i = j = 0

    while i < N:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1

        if j == M:
            return i - j  # знайдено

    return -1


# ---------- Алгоритм Боєра-Мура (поганий символ) ----------

def build_shift_table(pattern):
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, pattern):
    if not pattern:
        return 0

    shift_table = build_shift_table(pattern)
    i = 0
    plen = len(pattern)
    tlen = len(text)

    while i <= tlen - plen:
        j = plen - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1

        if j < 0:
            return i  # знайдено

        i += shift_table.get(text[i + plen - 1], plen)

    return -1


# ---------- Алгоритм Рабіна-Карпа ----------

def polynomial_hash(s, base=256, modulus=101):
    n = len(s)
    hash_value = 0
    for i, char in enumerate(s):
        power_of_base = pow(base, n - i - 1, modulus)
        hash_value = (hash_value + ord(char) * power_of_base) % modulus
    return hash_value


def rabin_karp_search(text, pattern):
    if not pattern:
        return 0

    substring_length = len(pattern)
    main_string_length = len(text)

    if substring_length > main_string_length:
        return -1

    base = 256
    modulus = 101

    substring_hash = polynomial_hash(pattern, base, modulus)
    current_slice_hash = polynomial_hash(text[:substring_length], base, modulus)

    h_multiplier = pow(base, substring_length - 1, modulus)

    for i in range(main_string_length - substring_length + 1):
        if substring_hash == current_slice_hash:
            if text[i:i + substring_length] == pattern:
                return i

        if i < main_string_length - substring_length:
            current_slice_hash = (current_slice_hash - ord(text[i]) * h_multiplier) % modulus
            current_slice_hash = (current_slice_hash * base + ord(text[i + substring_length])) % modulus
            if current_slice_hash < 0:
                current_slice_hash += modulus

    return -1


# ---------- Допоміжні функції для замірів ----------

def load_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8")


def measure_time(func, text, pattern, repeat=5):
    """
    Повертає середній час виконання функції func(text, pattern)
    за repeat повторів.
    """
    start = time.perf_counter()
    for _ in range(repeat):
        func(text, pattern)
    end = time.perf_counter()
    return (end - start) / repeat


def benchmark_for_text(text_name, text, pattern_exist, pattern_fake, repeat=5):
    algorithms = {
        "Boyer-Moore": boyer_moore_search,
        "KMP": kmp_search,
        "Rabin-Karp": rabin_karp_search,
    }

    print(f"\n=== Текст: {text_name} ===")
    print(f"Довжина тексту: {len(text)} символів")
    print(f"Підрядок (існує): {repr(pattern_exist)}")
    print(f"Підрядок (вигаданий): {repr(pattern_fake)}\n")

    results = {}

    for name, func in algorithms.items():
        t_exist = measure_time(func, text, pattern_exist, repeat=repeat)
        t_fake = measure_time(func, text, pattern_fake, repeat=repeat)
        results[name] = (t_exist, t_fake)
        print(f"{name:12} | існує: {t_exist:.6f} c | вигаданий: {t_fake:.6f} c")

    # пошук найшвидшого по цьому тексту (по сумі двох часів)
    best_algo = min(results.items(), key=lambda kv: kv[1][0] + kv[1][1])[0]
    print(f"\nНайшвидший алгоритм для {text_name}: {best_algo}\n")

    return results


if __name__ == "__main__":
    # Шляхи до файлів зі статтями
    article1_path = "article1.txt"
    article2_path = "article2.txt"

    # ЗАМИНИ ЦІ РЯДКИ на свої підрядки:
    # вони мають існувати/не існувати в текстах відповідно
    pattern1_exist = "алгоритм"
    pattern1_fake = "qwerty_not_exists_123"

    pattern2_exist = "граф"
    pattern2_fake = "xyz_not_here_456"

    text1 = load_text(article1_path)
    text2 = load_text(article2_path)

    print("Порівняння алгоритмів пошуку підрядка (Boyer-Moore, KMP, Rabin-Karp)")
    print("Вимірювання за допомогою time.perf_counter(), усереднення по декількох запусках.\n")

    results1 = benchmark_for_text("article1.txt", text1, pattern1_exist, pattern1_fake)
    results2 = benchmark_for_text("article2.txt", text2, pattern2_exist, pattern2_fake)

    # При бажанні можна зберегти результати в окремий файл або просто переписати в report.md вручну
