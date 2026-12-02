# Kalkulator – analiza testowa

## A2 – warunki i akcje

### Warunki
| ID | Warunek | Wymaganie |
|----|---------|-----------|
| W1 | Klient ma kartę stałego klienta (T/N) | R-1, R-2 |
| W2 | Wartość koszyka przed rabatem ≥ 200,00 zł (T/N) | R-2 |
| W3 | Kod rabatowy to poprawny „STUDENT10" (T/N; wielkość liter bez znaczenia) | R-1 |

### Akcje
| ID | Akcja | Wymaganie |
|----|-------|-----------|
| A1 | Ustalenie rabatu: 0%, 10% lub 15% | R-1 |
| A2 | Ustalenie, czy dostawa jest darmowa | R-2 |

### Czy sposób dostawy (R-3) wpływa na decyzję o darmowej dostawie?
Nie. O darmowej dostawie decydują tylko W1 (karta) i W2 (≥ 200 zł).
R-3 określa tylko koszt dostawy, gdy nie jest darmowa (kurier 15 zł).
Na razie przyjmuję stały sposób dostawy: kurier.

## A3 – pełna tablica decyzyjna

| | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 |
|---|---|---|---|---|---|---|---|---|
| W1 karta | T | T | T | T | N | N | N | N |
| W2 ≥ 200 | T | T | N | N | T | T | N | N |
| W3 kod OK | T | N | T | N | T | N | T | N |
| **A1 rabat %** | 15 | 10 | 15 | 10 | 10 | 0 | 10 | 0 |
| **A2 dostawa 0** | X | X | X | X | X | X | | |

### Zasady użyte do wypełnienia
- A1 (R-1): karta i kod = 15%, tylko jedno z nich = 10%, żadne = 0%.
- A2 (R-2): darmowa dostawa, gdy jest karta LUB wartość ≥ 200 zł.

### Czy któraś kombinacja jest nieosiągalna?
Nie. Warunki są od siebie niezależne: kartę można mieć lub nie,
wartość koszyka i kod można wpisać dowolnie.



## A4 – minimalizacja

### Scalanie kolumn
Szukam par kolumn o identycznych akcjach (A1 i A2), różniących się jednym warunkiem:

- **R1 + R3** → M1: te same akcje (15%, darmowa dostawa), różnią się tylko W2 (T/N) → W2 = „–"
- **R2 + R4** → M2: te same akcje (10%, darmowa dostawa), różnią się tylko W2 (T/N) → W2 = „–"

Pozostałych par nie da się scalić, bo różnią się akcją:
- R5 i R6 różnią się W3, ale mają inny rabat (10% vs 0%)
- R5 i R7 różnią się W2, ale mają inną dostawę (darmowa vs płatna)
- R6 i R8 różnią się W2, ale mają inną dostawę
- R7 i R8 różnią się W3, ale mają inny rabat (10% vs 0%)

Po scaleniu M1 i M2 kolejnych scaleń nie ma, bo M1 i M2 mają różny rabat.

### Tablica zminimalizowana

| | M1 | M2 | M3 | M4 | M5 | M6 |
|---|---|---|---|---|---|---|
| W1 karta | T | T | N | N | N | N |
| W2 ≥ 200 | – | – | T | T | N | N |
| W3 kod OK | T | N | T | N | T | N |
| **A1 rabat %** | 15 | 10 | 10 | 0 | 10 | 0 |
| **A2 dostawa 0** | X | X | X | X | | |

M1 = R1 + R3, M2 = R2 + R4, M3 = R5, M4 = R6, M5 = R7, M6 = R8.

### Kontrola sumy
Każda „–" zastępuje 2 kolumny: 2 + 2 + 1 + 1 + 1 + 1 = 8 = 2³

### Odpowiedź
Do 100% pokrycia tablicy zminimalizowanej wystarczy **6 testów** (zamiast 8).


## A5 – dane konkretne (kurier)

Dane: W2 = T → wartość 250.00, W2 = N → wartość 100.00;
W3 = T → kod STUDENT10, W3 = N → kod pusty.
Wzór: do zapłaty = wartość × (100 − rabat) / 100 + dostawa

| Reguła | Wartość | Karta | Kod | Rabat | Dostawa | Do zapłaty |
|--------|---------|-------|-----|-------|---------|------------|
| R1 | 250.00 | tak | STUDENT10 | 15% | 0.00  | 212.50 |
| R2 | 250.00 | tak | –         | 10% | 0.00  | 225.00 |
| R3 | 100.00 | tak | STUDENT10 | 15% | 0.00  | 85.00  |
| R4 | 100.00 | tak | –         | 10% | 0.00  | 90.00  |
| R5 | 250.00 | nie | STUDENT10 | 10% | 0.00  | 225.00 |
| R6 | 250.00 | nie | –         | 0%  | 0.00  | 250.00 |
| R7 | 100.00 | nie | STUDENT10 | 10% | 15.00 | 105.00 |
| R8 | 100.00 | nie | –         | 0%  | 15.00 | 115.00 |

### Obliczenia
- R1: 250 × 85 / 100 = 212.50; dostawa 0.00 → **212.50**
- R2: 250 × 90 / 100 = 225.00; dostawa 0.00 → **225.00**
- R3: 100 × 85 / 100 = 85.00; dostawa 0.00 → **85.00**
- R4: 100 × 90 / 100 = 90.00; dostawa 0.00 → **90.00**
- R5: 250 × 90 / 100 = 225.00; dostawa 0.00 → **225.00**
- R6: 250 × 100 / 100 = 250.00; dostawa 0.00 → **250.00**
- R7: 100 × 90 / 100 = 90.00; + 15.00 → **105.00**
- R8: 100 × 100 / 100 = 100.00; + 15.00 → **115.00**


## A6 – test ręczny

| Reguła | Dane (wartość / karta / kod / dostawa) | Oczekiwane (rabat / dostawa / do zapłaty) | Rzeczywiste (rabat / dostawa / do zapłaty) | Zgodne? |
|--------|----------------------------------------|-------------------------------------------|---------------------------------------------|---------|
| R1 | 250.00 / tak / STUDENT10 / kurier | 15% / 0.00 / 212.50 | 20% / 0.00 / 200.00 | NIE |
| R7 | 100.00 / nie / STUDENT10 / kurier | 10% / 15.00 / 105.00 | 10% / 15.00 / 105.00 | tak |

### Adres strony po obliczeniu
- R1: http://localhost/sklepTo/kalkulator.php?wartosc=250&karta=1&kod=STUDENT10&dostawa=kurier&oblicz=1
- R7: http://localhost/sklepTo/kalkulator.php?wartosc=100&kod=STUDENT10&dostawa=kurier&oblicz=1


### Rozbieżności
- **R1**: dane 250.00, karta tak, kod STUDENT10, kurier. Oczekiwano rabatu 15% i do zapłaty 212.50, aplikacja pokazała 20% i 200.00.
  Prawdopodobna przyczyna: rabaty za kartę i kod są sumowane (10% + 10%), a R-1 mówi, że się nie sumują (karta ORAZ kod = 15%).





## C5 – uruchomienie i analiza

`pytest -v test_awb.py` → 14 passed

2. **Ile przypadków powstało:** 5 + 2 + 6 = 13 (plus 1 własny przypadek z punktu 5, razem 14).
3. **Który przypadek wykryłby `>` zamiast `>=` w R-2:** `200.00`.
   Przy błędnym `>` kwota równa progowi miałaby płatną dostawę (15,00 zł, do zapłaty 215,00 zł), a test oczekuje 0,00 zł.
4. **Dlaczego próg testujemy dla klienta bez karty:** klient z kartą ma darmową dostawę niezależnie od wartości koszyka (R-2: karta LUB ≥ 200). Przy karcie nie widać, czy zadziałał próg. Tylko bez karty o dostawie decyduje sama wartość.
5. **`"1 000.00"` (ze spacją):** poprawny wynik według R-4 to błąd. R-4 dopuszcza tylko liczbę z kropką lub przecinkiem i najwyżej 2 miejscami po nim, bez spacji jako separatora tysięcy. Przypadek dopisany do listy niepoprawnych w `test_zakres_niepoprawny` (test przechodzi).






## D2
2. **Czy w E1 rabat 10% jest zgodny z tablicą z części A?**
   Tak. E1 to karta, bez kodu, wartość 100.00. Karta bez kodu daje 10% (R-1), tak jak w R4 w tablicy A (100.00, karta, bez kodu → 10%, do zapłaty 90.00). Dostawa jest darmowa dzięki karcie, więc do zapłaty 90.00 zł.
3. **Ile testów dla pełnej tablicy z wpisami rozszerzonymi? Ile zaoszczędziła minimalizacja?**
   Pełna tablica: 2 × 2 × 3 = 12 testów. Po minimalizacji: 5 testów (6 + 3 + 1 + 1 + 1 = 12). Minimalizacja zaoszczędziła 7 testów.




## E
2. **Czasy:** UI: 4,43 s, GET: 0,36 s → wariant GET jest ok. 12 razy szybszy (4,43 / 0,36 ≈ 12,3).
3. **Czego nie sprawdza test przez adres:** działania samego formularza w przeglądarce: etykiet i tekstów przy polach, kontrolek (czy checkbox i radio da się kliknąć i poprawnie zmieniają stan), przycisku „Oblicz", walidacji po stronie przeglądarki oraz JavaScriptu i wyglądu strony. Test wysyła gotowe parametry, więc sprawdza tylko logikę po stronie serwera.
4. **Które testy zostają w UI, a które idą „niżej":**
   - W UI zostawiam kilka testów dymnych z pełną ścieżką użytkownika (np. po jednym teście z kartą i bez karty, test z błędem w polu wartości) oraz testy samych kontrolek (checkbox, radio, komunikaty).
   - „Niżej" (przez adres GET) przenoszę testy danych, które sprawdzają tylko reguły biznesowe: pełna tablica R1–R8, wartości graniczne i zakres, klasy kodu rabatowego. Jest ich dużo i są wolne w UI.



## E5 – raport defektu

### DEF-1: Rabat 20% zamiast 15% przy karcie stałego klienta i kodzie STUDENT10

| Pole | Treść |
|------|-------|
| **Tytuł** | Kalkulator zamówienia (kalkulator.php): klient z kartą stałego klienta i poprawnym kodem STUDENT10 dostaje rabat 20% zamiast 15% (rabaty są sumowane) |
| **Kroki** | 1. Otwórz `http://localhost/sklepTo/kalkulator.php?wartosc=250&karta=1&kod=STUDENT10&dostawa=kurier&oblicz=1` (równoważnie: wpisz wartość 250, zaznacz „Mam kartę stałego klienta", wpisz kod STUDENT10, wybierz kuriera, kliknij „Oblicz").<br>2. Odczytaj rabat i kwotę do zapłaty.<br>Reguła z tablicy decyzyjnej: R1 (karta T, ≥ 200 T, kod T). Drugi przypadek: R3 (wartość 100.00, karta, STUDENT10): `...?wartosc=100&karta=1&kod=STUDENT10&dostawa=kurier&oblicz=1` |
| **Oczekiwany** | Wg R-1: karta ORAZ poprawny kod → rabat 15% (rabaty się nie sumują).<br>R1: rabat 15%, dostawa 0.00 zł, do zapłaty 212.50 zł.<br>R3: rabat 15%, dostawa 0.00 zł, do zapłaty 85.00 zł. |
| **Rzeczywisty** | R1: rabat 20%, dostawa 0.00 zł, do zapłaty 200.00 zł.<br>R3: rabat 20%, dostawa 0.00 zł, do zapłaty 80.00 zł.<br>(zrzut ekranu: wynik dla R1, wartość 250, karta, STUDENT10: Rabat 20%, Do zapłaty 200.00 zł)<br>Prawdopodobna przyczyna: rabat za kartę (10%) i za kod (10%) są sumowane. Pozostałe reguły (R2, R4–R8) działają poprawnie. |
| **Waga** | Wysoka (finansowa). Sklep udziela każdemu klientowi z kartą i kodem o 5 punktów procentowych większego rabatu, niż wynika ze specyfikacji, np. 12,50 zł straty przy zamówieniu za 250 zł. Dotyczy każdej wartości zamówienia. Błąd nie blokuje działania kalkulatora, a wyniki są wiarygodnie wyglądające, więc łatwo go przeoczyć. |
| **Test** | `test_regula[R1]`, `test_regula[R3]` (test_tablica.py)<br>`test_regula_get[R1]`, `test_regula_get[R3]` (test_get.py) |



## Zadania samodzielne

3. Ile kolumn ma pełna tablica 3 warunków logicznych + sposobu dostawy?

2 × 2 × 2 × 3 = 24 kolumny (karta, ≥ 200, kod: po 2 wartości; dostawa: 3 wartości). Dla porównania tablica z D1 miała 12, bo pomijała kod (kod nie wpływa na koszt dostawy).




4. **Pytanie do analityka:** Wartość 0.05 zł z kartą (rabat 10%) daje 0,045 zł do zapłaty.
Specyfikacja nie określa zaokrąglania. Jak zaokrąglić do groszy: matematycznie (0,05 zł, połówka w górę), w dół (0,04 zł) czy w górę na korzyść sklepu? Czy ta zasada dotyczy też innych kwot, gdzie wynik ma trzy miejsca po przecinku?

http://localhost/sklepTo/kalkulator.php?wartosc=0.05&karta=1&dostawa=kurier&oblicz=1
Aplikacja pokazała: rabat 10%, dostawa 0.00 zł, do zapłaty 0.05 zł (0,045 zaokrąglone w górę do 0,05).




