# Polityka prywatności Betterfly Connector

[English version](PRIVACY.en.md)

Obowiązuje od: 22 grudnia 2026

## 1. Kto odpowiada za dane

Usługę Betterfly Connector prowadzi Roman Chekhaniuk („Operator”), osoba prywatna, bezpłatnie i poza działalnością
gospodarczą. Kontakt w sprawach danych osobowych: rochek_03@protonmail.com.

Operator nie jest powiązany z Comarch.

Operator występuje w dwóch rolach:

- **administrator** danych potrzebnych do prowadzenia usługi: połączeń, licencji i korespondencji (pkt 2),
- **podmiot przetwarzający** dane z faktur, kontrahentów i produktów, których administratorem jest użytkownik (pkt 3).

## 2. Dane, których administratorem jest Operator

| Dane | Cel | Podstawa prawna (RODO) | Jak długo |
|---|---|---|---|
| Identyfikator połączenia, daty utworzenia i ostatniego użycia | Działanie usługi | art. 6 ust. 1 lit. b, a gdy użytkownik działa w imieniu firmy, lit. f | Do 90 dni bez użycia |
| Client ID i Client Secret do Betterfly (zaszyfrowane), 4 ostatnie znaki Client ID, data zapisania | Dostęp do konta Betterfly na polecenie użytkownika | jak wyżej | Do usunięcia przez użytkownika lub razem z połączeniem |
| Dane logowania OAuth aplikacji czatu | Utrzymanie zalogowania | jak wyżej | 90 dni od ostatniego odświeżenia dostępu |
| Skrót klucza licencji lub znacznik okresu próbnego, identyfikator konta, rodzaj, data końca i ostatniego sprawdzenia licencji | Ograniczanie liczby użytkowników i jeden okres próbny na konto Betterfly | art. 6 ust. 1 lit. b i f | Dopóki działa usługa albo do uwzględnienia prośby o usunięcie |
| Adres e-mail i treść wiadomości z prośbą o licencję | Obsługa prośby i kontakt | art. 6 ust. 1 lit. b i f | Do 12 miesięcy od ostatniej wiadomości |
| Dzienniki błędów: nazwa operacji, kod błędu i kod odpowiedzi Betterfly | Utrzymanie i bezpieczeństwo usługi | art. 6 ust. 1 lit. f | Do 7 dni |

Przy wydruku w nieznanym formacie dziennik zawiera też jego rozmiar, nazwy pól i pierwsze znaki, w których litery i cyfry są
zamaskowane.

Identyfikator konta w okresie próbnym jest skrótem numeru formy płatności z Betterfly. Dzięki niemu nowy klucz API nie
rozpoczyna kolejnego okresu próbnego.

Podanie danych jest dobrowolne, ale bez klucza API Betterfly usługa nie działa.

## 3. Dane z Betterfly

Faktury, dane kontrahentów, produkty, płatności i wydruki **przechodzą przez usługę, ale nie są w niej zapisywane**.
Operator przetwarza je wyłącznie po to, aby wykonać polecenie użytkownika. Zasady powierzenia opisuje pkt 8
[regulaminu](TERMS.md).

## 4. Komu dane są przekazywane

- **Cloudflare, Inc.** (USA): hosting usługi, baza danych i dzienniki.
- **Comarch**: usługa łączy się z kontem Betterfly użytkownika na podstawie jego własnej umowy z Comarch.
- **Dostawca czatu** wybrany przez użytkownika, na przykład OpenAI lub Anthropic: otrzymuje odpowiedzi usługi, w tym dane
  z faktur, o które użytkownik zapytał. Przetwarza je na podstawie własnej umowy z użytkownikiem.
- **Dostawca poczty Operatora**: wiadomości z prośbą o licencję.

Operator nie sprzedaje danych, nie używa ich do reklam ani do trenowania modeli AI.

## 5. Przekazywanie poza EOG

Klucze Betterfly, połączenia i dane logowania są trwale przechowywane w Unii Europejskiej. Poza EOG mogą trafić:

- do bazy licencji w Stanach Zjednoczonych: skrót klucza licencji, identyfikator konta, rodzaj i daty licencji oraz, jeśli
  Operator je zapisze, zaszyfrowany adres e-mail i notatka,
- do centrów danych Cloudflare na całym świecie: ruch sieciowy, tymczasowe kopie danych logowania i dzienniki błędów.

Cloudflare, Inc. jest firmą amerykańską. Przekazywanie danych opiera się na jej certyfikacji EU-U.S. Data Privacy Framework,
a w razie jej utraty na standardowych klauzulach umownych z
[umowy powierzenia Cloudflare](https://www.cloudflare.com/cloudflare-customer-dpa/).

## 6. Bezpieczeństwo

- Client ID i Client Secret są szyfrowane algorytmem AES-256-GCM, a połączenie z usługą używa HTTPS.
- Zapisany klucz nie jest nigdy ponownie wyświetlany. Usługa jest współdzielona, więc Operator ma techniczną możliwość jego
  odszyfrowania. Robi to wyłącznie automatycznie, aby wykonać polecenie użytkownika.
- Klucz jest przypisany do jednego połączenia. Inna osoba z tą samą licencją nie uzyska dzięki niej dostępu do faktur.

## 7. Usuwanie danych

- Klucz Betterfly można usunąć w ustawieniach lub poleceniem w czacie. Usunięcie działa od razu w bieżącym połączeniu.
- Zaszyfrowana kopia pozostaje w historii bazy danych przez 7 dni.
- Aby odciąć wszystkie połączenia jednocześnie, należy unieważnić klucz API w Betterfly.
- O usunięcie pozostałych danych można poprosić pod adresem z pkt 1.

## 8. Prawa użytkownika

Przysługuje Ci prawo dostępu do danych, ich sprostowania, usunięcia, ograniczenia przetwarzania i przenoszenia oraz prawo
sprzeciwu wobec przetwarzania na podstawie prawnie uzasadnionego interesu. Możesz też wnieść skargę do Prezesa Urzędu
Ochrony Danych Osobowych.

Operator nie podejmuje wobec użytkowników decyzji opartych wyłącznie na zautomatyzowanym przetwarzaniu, w tym profilowaniu,
które wywołują skutki prawne.

Jeśli Twoje dane znajdują się na fakturze użytkownika usługi, skontaktuj się z wystawcą lub odbiorcą tej faktury: to on jest
ich administratorem.

## 9. Pliki cookie

Strona logowania używa tylko niezbędnego, tymczasowego pliku cookie, który zabezpiecza logowanie i wygasa po 10 minutach.
Usługa nie używa plików cookie do reklam ani analityki.

## 10. Zmiany

Nowa wersja polityki jest publikowana w tym miejscu z datą obowiązywania.
