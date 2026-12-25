# py-measurement.api

Ett REST-API för mätningar av inomhustemperatur, byggt med Python och FastAPI. Det är en
Python-version av mitt anvarsområde i grupparbetet (Grupp H) som skrevs i C#. 
Detta API är byggt modulärt där alla områden är uppdelade i olika filer för att kunna skala upp programmet vid behov. API:et tar emot mätningar och skickar tillbaka senaste mätningen. Det finns 4 olika automatiserade tester skrivna under två separata filer: "add_temperature_test och test_get_latest_temperature". När man testar med unittest så visar unittest att det är 2 tester då unittest tolkar endast antalet filer den testar men inte antalet test skrivna i filerna. En av testerna testar om programmet kan ta emot negativ temperatur dvs minus grader för inomhus temperatur och då får man status-code 400 enligt. Testet är godkänd då negativa mätningar ska inte kunna tas emot för inomhus temperatur enligt krav.
Programmet testades även i Postman med den angivna datan skrivet i json format. Testerna ger det förväntade svaret och skickar status coder enligt koden dvs både de manuella och de automatiserade testerna är godkända. Nedan finns strukturen och beskrivning av programmet.  

## Struktur

```text
py-measurement.api/
├── main.py
├── modules/
│   ├── endpoints/inside_temperature_endpoint.py
│   ├── models/inside_temperature_measurement.py
│   ├── repository/inside_temperature_repository.py
│   └── services/inside_temperature_services.py
└── api_tests/
    └── endpoints_tests/
        └── temperature_tests/
            ├── api_test_base.py
            ├── test_add_temperature.py
            └── test_get_latest_temperature.py
```

## Delarna

### Modellen: InsideTemperatureMeasurement

Alla fält är obligatoriska.

| Fält i koden | Namn i JSON | Typ |
|---|---|---|
| DeviceId | deviceId | str, inte tom |
| Type | type | str, inte tom |
| Location | location | str, inte tom |
| Value | value | Decimal |
| Unit | unit | str, inte tom |
| Timestamp | timestamp | datetime med tidszon |

Modellen har `populate_by_name=True`, så både `deviceId` och `DeviceId` godtas
(däremot inte `device_id`). `Value` skrivs ut som ett tal i JSON.

### Servicen: InsideTemperatureService

Håller mätningarna i en egen lista i minnet.

- `add_temperature_measurement(measurement)` sparar en mätning och returnerar 201.
- `get_temperature_history()` returnerar en kopia av listan.
- `get_latest_temperature()` returnerar `(200, mätning)` eller `(404, None)`.

### Repositoryt: InsideTemperatureRepository

Har metoderna `Add`, `GetAll` och `GetLatest`. Det används inte ännu, eftersom servicen
lagrar mätningarna själv.

### Endpoints

| Metod | Väg | Svar |
|---|---|---|
| POST | `/api/measurements/insidetemperature` | 201, eller 400 vid ogiltig data |
| GET | `/api/measurements/insidetemperature` | 200 med hela historiken |
| GET | `/api/measurements/insidetemperature/latest` | 200, eller 404 om ingen mätning finns |

### main.py

`create_app()` skapar appen, lägger en service i `app.state.measurement_service`,
kopplar in routern och svarar 400 (i stället för 422) vid valideringsfel.

## Installera

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install fastapi uvicorn httpx
```

## Starta

```powershell
python -m uvicorn main:create_app --factory --reload
```

Servern lyssnar på port 8000. API-dokumentationen finns på `http://localhost:8000/docs`.

## Anropa API:et

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/measurements/insidetemperature" `
  -Method Post -ContentType "application/json" -Body '{
    "deviceId": "sensor-01",
    "type": "temperature",
    "location": "inside",
    "value": 23.5,
    "unit": "C",
    "timestamp": "2026-12-24T09:00:00+01:00"
  }'

Invoke-RestMethod -Uri "http://localhost:8000/api/measurements/insidetemperature/latest"
```

## Tester

Testerna använder `unittest` och anropar appen direkt med `httpx`, utan att servern
behöver startas. Kör från projektets rotmapp:

```powershell
python -m unittest discover -v
```

| Test | Kontrollerar |
|---|---|
| `test_should_return_201_when_measurement_is_valid` | Mätning med alla fält ger 201 och tom kropp |
| `test_should_return_400_when_measurement_is_invalid` | Mätning med tom `Unit` (övriga fält ifyllda) ger 400 och tom kropp |
| `test_should_return_not_found_when_no_measurements_exist` | Tom lista ger 404 och tom kropp |
| `test_should_return_latest_measurement_when_multiple_measurements_exist` | Den nyaste mätningen returneras, även när en äldre sparas efter den |


