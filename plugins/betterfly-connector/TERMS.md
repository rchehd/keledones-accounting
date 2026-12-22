# Regulamin Betterfly Connector

[English version](TERMS.en.md)

Obowiązuje od: 22 grudnia 2026

## 1. Kto świadczy usługę

Usługę prowadzi Roman Chekhaniuk („Operator”), osoba prywatna, bezpłatnie i poza działalnością gospodarczą.
Kontakt: rochek_03@protonmail.com.

Betterfly Connector jest nieoficjalny. Nie jest powiązany z Comarch, zatwierdzony ani wspierany przez Comarch. Comarch
i Betterfly to znaki towarowe ich właściciela.

## 2. Czym jest usługa

Betterfly Connector łączy aplikację czatu AI (na przykład ChatGPT, Claude lub Codex) z kontem użytkownika w Comarch Betterfly.
Na polecenie użytkownika usługa:

- wyszukuje i pokazuje faktury sprzedaży oraz faktury przychodzące,
- udostępnia wydruk faktury sprzedaży pod linkiem ważnym 15 minut,
- tworzy, kopiuje, zmienia i usuwa **szkice** faktur w PLN,
- zapisuje w Betterfly informację o płatności,
- wyszukuje i dodaje kontrahentów oraz produkty.

Usługa **nie zatwierdza faktur, nie wysyła ich do KSeF i nie wykonuje przelewów**. Nie świadczy też doradztwa podatkowego,
księgowego ani prawnego.

## 3. Wymagania

Potrzebne są: konto Comarch Betterfly z dostępem do Publicznego API, aplikacja obsługująca zdalne serwery MCP, przeglądarka
i dostęp do internetu.

Usługa służy do pracy z kontem Betterfly własnej firmy lub firmy, która upoważniła do tego użytkownika.

## 4. Zawarcie i zakończenie umowy

1. Umowa zostaje zawarta z chwilą zalogowania się do usługi. Link do regulaminu znajduje się na stronie logowania.
2. Użytkownik może ją zakończyć w każdej chwili: usuwa zapisany klucz Betterfly i odłącza konektor.
3. Operator może zakończyć świadczenie usługi z wyprzedzeniem 30 dni, a w razie naruszenia regulaminu lub zagrożenia
   bezpieczeństwa zablokować dostęp od razu.
4. Połączenie nieużywane przez 90 dni jest usuwane razem z kluczem.

## 5. Okres próbny i klucz licencji

1. Usługa jest bezpłatna. Klucz licencji nie jest sprzedawany: służy tylko do ograniczania liczby użytkowników i obciążenia
   bezpłatnego serwera.
2. Bez klucza z usługi można korzystać przez 30 dni od zapisania pierwszego klucza Betterfly. Na jedno konto Betterfly
   przysługuje jeden taki okres.
3. Potem dostęp do faktur wymaga klucza lub przedłużenia, o które prosi się w ustawieniach usługi. Operator może odmówić,
   na przykład z powodu limitów serwera.

## 6. Obowiązki użytkownika

Użytkownik:

- podaje klucz Betterfly wyłącznie w ustawieniach usługi, a klucz licencji na stronie logowania lub w ustawieniach, nigdy
  w treści czatu,
- korzysta tylko z kont Betterfly, do których ma prawo, i nie udostępnia swojej licencji innym,
- nie dostarcza treści bezprawnych i nie zakłóca działania usługi,
- **sprawdza każdy szkic i każdą zapisaną płatność w Betterfly**, zwłaszcza kwoty, stawki VAT, daty i numery rachunków.

Model AI może błędnie zrozumieć polecenie. Zapisanej płatności nie można cofnąć z czatu, a usuniętego szkicu nie można
przywrócić.

## 7. Dostępność i odpowiedzialność

1. Usługa zależy od API Comarch Betterfly, Cloudflare i aplikacji czatu. Operator nie gwarantuje nieprzerwanego działania.
2. Decyzje o zatwierdzeniu faktury, wysłaniu jej do KSeF i rozliczeniach podatkowych podejmuje użytkownik i on za nie odpowiada.
3. Usługa jest bezpłatna i udostępniana w takim stanie, w jakim jest. W zakresie dozwolonym przez prawo Operator odpowiada
   tylko za szkodę wyrządzoną umyślnie lub wskutek rażącego niedbalstwa.
4. Nie ogranicza to praw, których nie można wyłączyć, w tym praw konsumentów i praw wynikających z RODO.

## 8. Powierzenie przetwarzania danych osobowych

Ten punkt jest umową powierzenia w rozumieniu art. 28 RODO. Użytkownik jest administratorem danych z faktur, a jeśli działa
dla innej firmy, zapewnia, że ma prawo je powierzyć.

1. **Zakres.** Dane kontrahentów i osób na fakturach: nazwy, imiona i nazwiska, adresy, NIP, dane kontaktowe, numery
   rachunków, treść i kwoty faktur oraz płatności.
2. **Cel i czas.** Wyłącznie wykonywanie poleceń użytkownika w Betterfly, przez czas korzystania z usługi. Operator nie zapisuje
   tych danych w bazie usługi.
3. **Polecenia.** Operator przetwarza dane tylko na udokumentowane polecenie użytkownika. Poleceniem jest wywołanie narzędzia
   usługi z czatu lub ustawień. Operator informuje użytkownika, jeśli uzna, że polecenie narusza przepisy.
4. **Poufność i bezpieczeństwo.** Dostęp mają tylko osoby zobowiązane do poufności. Operator stosuje środki opisane w pkt 6
   [polityki prywatności](PRIVACY.md).
5. **Dalsze powierzenie.** Użytkownik zgadza się na korzystanie z Cloudflare, Inc. O zmianie lub dodaniu podwykonawcy Operator
   informuje 14 dni wcześniej w sposób opisany w pkt 10, a użytkownik może się sprzeciwić i zakończyć umowę. Operator nakłada na podwykonawcę
   takie same obowiązki ochrony danych i odpowiada za jego działania.
6. **Przekazywanie poza EOG.** Odbywa się na zasadach opisanych w pkt 5 polityki prywatności.
7. **Pomoc.** Operator pomaga użytkownikowi odpowiadać na żądania osób, których dane dotyczą, i wypełniać obowiązki z art. 32–36
   RODO.
8. **Naruszenia.** O naruszeniu ochrony danych Operator zawiadamia użytkownika bez zbędnej zwłoki, najpóźniej w ciągu 48
   godzin od jego stwierdzenia: e-mailem, jeśli zna jego adres, a w pozostałych przypadkach w sposób opisany w pkt 10.
9. **Kontrola.** Operator udostępnia informacje potrzebne do wykazania zgodności z art. 28 RODO i umożliwia audyt po
   uzgodnieniu terminu.
10. **Zakończenie.** Po zakończeniu umowy klucz Betterfly jest usuwany na zasadach z pkt 7 polityki prywatności. Dane z faktur
    nie są przechowywane, więc nie wymagają zwrotu.

## 9. Reklamacje

Reklamację można wysłać na adres e-mail z pkt 1. Operator odpowiada w ciągu 14 dni. Nie należy podawać w niej kluczy ani haseł.

## 10. Zmiany i prawo właściwe

1. O istotnej zmianie regulaminu Operator informuje co najmniej 14 dni wcześniej na
   [stronie wtyczki w GitHub](https://github.com/rchehd/keledones-accounting).
2. Stosuje się prawo polskie. Spory z przedsiębiorcami rozstrzyga sąd właściwy dla miejsca zamieszkania Operatora. Nie ogranicza to praw
   konsumentów.
