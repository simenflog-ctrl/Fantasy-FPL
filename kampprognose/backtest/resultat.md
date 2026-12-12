# Backtest: kampmodellen mot markedet

Kjørt 12.12.2026. Walk-forward: hver runde predikeres med lagstyrke trent kun på tidligere runder, med FPL-motorens estimator og innstillinger.

Markedet er snittoddsen fra football-data.co.uk (marginen fjernet). Historiske odds fra Norsk Tipping finnes ikke; NT måles fra runde 15 i 2026-27.

Kalibrering på 2023-24 til 2025-26: k = 1.0127, ρ = -0.0706. 2026-27 er utenfor kalibreringsutvalget.

Riktig resultat = mest sannsynlige enkeltresultat. Riktig stilling = mest sannsynlige resultat innenfor tipset utfall. For markedet er begge avledet fra H/U/B-oddsen.

| Sesong | Kilde | Kamper | Riktig H/U/B | Logloss | RPS | Riktig resultat | Riktig stilling | Logloss resultat | Snitt P(U) |
|---|---|---|---|---|---|---|---|---|---|
| 2023-24 | Modell ukalibrert | 380 | 57.9 % | 0.935 | 0.1917 | – | – | – | 21.3 % |
| 2023-24 | Modell | 380 | 57.9 % | 0.935 | 0.1917 | 11.3 % | 10.3 % | 3.066 | 22.4 % |
| 2023-24 | Marked før runden | 380 | 58.9 % | 0.909 | 0.1838 | 11.1 % | 8.7 % | 3.048 | 22.4 % |
| 2023-24 | Marked ved avspark | 380 | 60.0 % | 0.901 | 0.1808 | – | – | – | 22.6 % |
| 2024-25 | Modell ukalibrert | 380 | 55.3 % | 0.979 | 0.2003 | – | – | – | 22.9 % |
| 2024-25 | Modell | 380 | 55.0 % | 0.978 | 0.2002 | 11.8 % | 10.0 % | 2.971 | 24.2 % |
| 2024-25 | Marked før runden | 380 | 54.2 % | 0.971 | 0.1974 | 11.6 % | 9.2 % | 2.953 | 23.0 % |
| 2024-25 | Marked ved avspark | 380 | 55.5 % | 0.967 | 0.1961 | – | – | – | 23.3 % |
| 2025-26 | Modell ukalibrert | 380 | 46.8 % | 1.036 | 0.2111 | – | – | – | 24.4 % |
| 2025-26 | Modell | 380 | 46.8 % | 1.034 | 0.2110 | 13.4 % | 8.7 % | 2.897 | 25.8 % |
| 2025-26 | Marked før runden | 380 | 49.5 % | 1.015 | 0.2053 | 12.4 % | 10.3 % | 2.868 | 24.5 % |
| 2025-26 | Marked ved avspark | 380 | 49.5 % | 1.012 | 0.2045 | – | – | – | 24.8 % |
| 2026-27 | Modell ukalibrert | 140 | 45.7 % | 1.040 | 0.2042 | – | – | – | 23.3 % |
| 2026-27 | Modell | 140 | 45.7 % | 1.035 | 0.2039 | 11.4 % | 10.0 % | 2.947 | 24.6 % |
| 2026-27 | Marked før runden | 140 | 46.4 % | 1.043 | 0.2091 | 15.0 % | 7.9 % | 2.956 | 24.4 % |
| 2026-27 | Marked ved avspark | 140 | 46.4 % | 1.043 | 0.2084 | – | – | – | 24.5 % |
| alle | Modell ukalibrert | 1280 | 52.5 % | 0.989 | 0.2014 | – | – | – | 22.9 % |
| alle | Modell | 1280 | 52.4 % | 0.988 | 0.2013 | 12.1 % | 9.7 % | 2.975 | 24.2 % |
| alle | Marked før runden | 1280 | 53.4 % | 0.974 | 0.1970 | 12.0 % | 9.2 % | 2.956 | 23.4 % |
| alle | Marked ved avspark | 1280 | 54.1 % | 0.969 | 0.1954 | – | – | – | 23.7 % |

Faktisk andel uavgjort: 2023-24 21.6 %, 2024-25 24.5 %, 2025-26 27.4 %, 2026-27 30.0 %.
