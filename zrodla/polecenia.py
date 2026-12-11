# Dokładna treść poleceń z „Listy tematów na kolokwium wykładowe z Podstaw elektroniki 2026/2027”.
IDEAL = ("Założyć, że użyty wzmacniacz operacyjny ma cechy wzmacniacza idealnego, tzn.: jego wzmocnienie napięciowe "
         "jest nieskończone z otwartą pętlą sprzężenia zwrotnego i prądy płynące do wejść „+” i „−” wzmacniacza "
         "operacyjnego są równe zero.")
IDEAL_GDY = ("gdy użyty wzmacniacz operacyjny ma cechy wzmacniacza idealnego, tzn.: jego wzmocnienie napięciowe jest "
             "nieskończone z otwartą pętlą sprzężenia zwrotnego i prądy płynące do wejść „+” i „−” wzmacniacza "
             "operacyjnego są równe zero.")

P = {
1: "Sformułować I i II prawo Kirchhoffa. Podać przykład zastosowania (z rysunkiem dowolnego obwodu) do co najmniej jednego wybranego węzła i jednego wybranego oczka układu.",
2: "Wyjaśnić zasadę/metodę superpozycji dla liniowych obwodów elektrycznych, z rysunkiem przykładowego obwodu zawierającego co najmniej dwa niezależne źródła.",
3: "Wyprowadzić wzory na rezystancję układu szeregowo oraz równolegle połączonych rezystorów (z rysunkiem).",
4: "Wyprowadzić wzory na pojemność układu szeregowo oraz równolegle połączonych kondensatorów (z rysunkiem).",
5: "Jak działa złącze p-n? Opisać polaryzację zaporową i w kierunku przewodzenia.",
6: "Narysować charakterystykę prądowo-napięciową diody półprzewodnikowej (złącze p-n). Podać równanie tej charakterystyki razem z opisem użytych oznaczeń.",
7: "Narysować schemat układu prostownika (jedno- albo dwupołówkowego) razem z kondensatorem pełniącym rolę prostego filtra dolnoprzepustowego. Jaki kształt przebiegu otrzymany na wyjściu tego układu zakładając, że na wejście doprowadzono przebieg sinusoidalnie zmienny i wyjście jest obciążone odbiornikiem typu rezystancyjnego?",
8: "Narysować charakterystykę prądowo-napięciową diody Zenera. W jakim prostym układzie można wykorzystać diodę Zenera jako stabilizator napięcia?",
9: "Opisać zasadę działania tranzystora bipolarnego (BJT) razem z rysunkiem jego struktury, narysować jego charakterystykę przejściową (tzn. prąd kolektora w funkcji prądu bazy) oraz podać symbole graficzne tranzystorów bipolarnych NPN i PNP.",
10: "Opisać 3 stany pracy tranzystora bipolarnego (BJT) z wykorzystaniem charakterystyki wyjściowej (tzn. prąd kolektora w funkcji napięcia kolektor-emiter) i zaznaczeniem na niej tych 3-ech obszarów pracy.",
11: "Narysować schematy trzech układów pracy tranzystora bipolarnego (BJT), tzn. układów różniących się sposobem wprowadzania i wyprowadzania sygnału z tranzystora. Jakie cechy charakterystyczne mają poszczególne układy?",
12: "Opisać zasadę działania tranzystora JFET razem z rysunkiem jego struktury oraz narysować rodzinę jego charakterystyk wyjściowych przy różnych napięciach bramki z oznaczeniem obszaru wzmocnienia i obszaru nasycenia.",
13: "Narysować schemat szeregowego obwodu RLC. Zapisać zespoloną impedancję tego obwodu i znaleźć częstotliwość rezonansową $f_0$, przy której natężenie prądu płynącego przez każdy z elementów R, L i C jest maksymalne.",
14: "Narysować schemat najprostszego filtra dolnoprzepustowego RC, tzn. filtra złożonego z jednego kondensatora i jednego rezystora. Znaleźć stosunek napięcia na wyjściu filtra $U_{WY}$ do napięcia wejściowego $U_{WE}$ w funkcji częstotliwości, przy założeniu, że wyjście filtra jest obciążone odbiornikiem o bardzo dużej impedancji. Znaleźć częstotliwość graniczną $f_0$, przy której $U_{WY}/U_{WE} = 1/\\sqrt{2}$.",
15: "Narysować schemat najprostszego filtra górnoprzepustowego RC, tzn. filtra złożonego z jednego kondensatora i jednego rezystora. Znaleźć stosunek napięcia na wyjściu filtra $U_{WY}$ do napięcia wejściowego $U_{WE}$ w funkcji częstotliwości, przy założeniu, że wyjście filtra jest obciążone odbiornikiem o bardzo dużej impedancji. Znaleźć częstotliwość graniczną $f_0$, przy której $U_{WY}/U_{WE} = 1/\\sqrt{2}$.",
16: "Porównać podstawowe parametry idealnego oraz rzeczywistego wzmacniacza operacyjnego. Wyjaśnić pojęcia „wzmocnienie różnicowe” oraz „wzmocnienie składowej wspólnej”.",
17: "Narysować schemat układu wzmacniacza operacyjnego z pętlą ujemnego sprzężenia zwrotnego, który pracuje jako liniowy wzmacniacz nieodwracający. Wykazać, że wzmocnienie napięciowe takiego układu zależy tylko od rezystorów użytych w pętli sprzężenia zwrotnego " + IDEAL_GDY,
18: "Narysować schemat układu wzmacniacza operacyjnego z pętlą ujemnego sprzężenia zwrotnego, który pracuje jako liniowy wzmacniacz odwracający. Wykazać, że wzmocnienie napięciowe takiego układu zależy tylko od rezystorów użytych w pętli sprzężenia zwrotnego " + IDEAL_GDY,
19: "Narysować schemat układu złożonego ze wzmacniacza operacyjnego i niezbędnych rezystorów, który pracuje jako liniowy wzmacniacz różnicowy. Wykazać, jak należy dobrać wartości rezystancji aby otrzymać układ o jednostkowym wzmocnieniu napięciowym dla obu wejść, tzn. $U_{OUT} = U_2 - U_1$. " + IDEAL,
20: "Narysować schemat układu ze wzmacniaczem operacyjnym pracującym jako układ różniczkujący i wykazać jak napięcie wyjściowe $U_{OUT}$ zależy od napięcia wejściowego $U_{IN}$. Rozważyć kształt przebiegu na wyjściu tego układu, gdy na wejście podawany jest przebieg trójkątny. " + IDEAL,
21: "Wyjaśnić jakie problemy stwarza zastosowanie komparatora bez histerezy do rzeczywistych przebiegów analogowych, które mogą podlegać zakłóceniom i zaszumieniu?",
22: "Narysować schemat komparatora z histerezą w układzie nieodwracającym. Wyprowadzić progowe napięcia wejściowe, przy których następuje przełączenie stanu wyjścia komparatora. Narysować charakterystykę przejściową układu z oznaczeniem kierunków przejść oraz progowych napięć wejściowych.",
23: "Narysować schemat komparatora z histerezą w układzie odwracającym. Wyprowadzić progowe napięcia wejściowe, przy których następuje przełączenie stanu wyjścia komparatora. Narysować charakterystykę przejściową układu z oznaczeniem kierunków przejść oraz progowych napięć wejściowych.",
24: "Narysować schemat komparatora okienkowego oraz jego charakterystykę przejściową z oznaczeniem napięć odniesienia. Czy jest możliwe dobranie napięć odniesienia $U_{REF1}$ i $U_{REF2}$ w taki sposób, aby wyjście układu nie przełączyło się nigdy przy dowolnych zmianach napięcia na wejściu komparatora okienkowego?",
25: "Zdefiniować operator nierównoważności (suma modulo 2) w działaniu $A \\oplus B$ poprzez operacje uznawane za podstawowe w algebrze Boole’a, tzn. iloczyn logiczny, suma logiczna i negacja. Podać międzynarodowy symbol bramki realizującej bezpośrednio operację nierównoważności $A \\oplus B$ i zaproponować schemat równoważnego układu złożonego z samych bramek NAND.",
26: "Zdefiniować operator równoważności (parzystości) w działaniu $A \\otimes B$ poprzez operacje uznawane za podstawowe w algebrze Boole’a, tzn. iloczyn logiczny, suma logiczna i negacja. Podać międzynarodowy symbol bramki realizującej bezpośrednio operację równoważności $A \\otimes B$ i zaproponować schemat równoważnego układu złożonego z samych bramek NOR.",
27: "Podać jeden z międzynarodowych symboli i tablicę prawdy bramki NAND (zanegowany iloczyn logiczny). Wykorzystując prawa De Morgana zaproponować schemat możliwie prostego układu zbudowanego z samych bramek NOR, który realizuje funkcję bramki NAND.",
28: "Podać jeden z międzynarodowych symboli i tablicę prawdy bramki NOR (zanegowana suma logiczna). Wykorzystując prawa De Morgana zaproponować schemat możliwie prostego układu zbudowanego z samych bramek NAND, który realizuje funkcję bramki NOR.",
29: "Zdefiniować standard napięć wykorzystywanych w układach TTL (Transistor-transistor logic) do reprezentowania stanu logicznego L (niskiego) oraz H (wysokiego). Omówić osobno wejścia i wyjścia elementów logicznych i wyjaśnić dlaczego standardy napięć dla wejść i wyjść nie są identyczne.",
30: "Czy istnieją bramki, których wyjścia wolno łączyć bezpośrednio ze sobą? Jeżeli tak, to jakie to są bramki i jakiemu działaniu odpowiada bezpośrednie połączenie ich wyjść?",
31: "Podać sposoby poprawnego postępowania z nadmiarowymi wejściami bramek wykonanych w technologii TTL. Rozważyć osobno przypadki bramek typu NAND oraz NOR. Czy dopuszczalne jest pozostawienie niepodłączonych wejść bramek?",
32: "Podać sposoby poprawnego postępowania z nadmiarowymi wejściami bramek wykonanych w technologii CMOS. Rozważyć osobno przypadki bramek typu NAND oraz NOR. Czy dopuszczalne jest pozostawienie niepodłączonych wejść bramek?",
33: """Zmienna Y zależy od zmiennych A, B i C wg podanej poniżej tabeli prawdy. Przedstawić tą zależność przy pomocy funkcji logicznej w postaci kanonicznej sumy (bez dalszej minimalizacji postaci funkcji)

| A | B | C | Y |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 0 | 0 | 1 | – |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 0 |

gdzie „–” symbolizuje stan dowolny.""",
34: "Przeprowadzić dowolną metodą syntezę możliwie prostej funkcji logicznej $Y = f(A, B, C)$, która odpowiada podanej tabeli prawdy:\n\n"
    "| A | B | C | D | Y | | A | B | C | D | Y |\n|---|---|---|---|---|---|---|---|---|---|---|\n" +
    "\n".join(
        "| " + " | ".join(format(i, "04b")) + f" | {1 if i in (0,1,4,5,7) else 0} | | " +
        " | ".join(format(i + 8, "04b")) + f" | {1 if i + 8 in (13,15) else 0} |"
        for i in range(8)),
35: "Narysować schemat układu złożonego z samych bramek NAND, który realizuje funkcję $Y = \\overline{A}\\,\\overline{C} + BD + C$. Zapisać przekształcenie danej funkcji z wykorzystaniem praw De Morgana do postaci, która odpowiada dosłownie strukturze układu na schemacie, tzn. wykorzystuje wyłącznie operatory negacji oraz zanegowanego iloczynu logicznego.",
}
