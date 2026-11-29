# Line · Same buses. Faster trips. Less fuel.

**Line is research software that redraws a city’s bus routes from public data and shows what each change would save in riders’ time, fuel, money and CO₂.** It was built on Baku’s 201 bus routes, then run on 25 more cities on five continents. In every one, it found a network with shorter trips for the same number of buses.

| AZN 7.27 million | 17,657 tonnes | 219 buses | 26 of 26 cities |
|:---:|:---:|:---:|:---:|
| of fuel saved a year in Baku, about US$4.3 million | of CO₂ kept out of the air each year | freed in Baku, with trips as fast as today | where Line found a better bus network |

<sub>Model estimates from public data for one redesign of Baku’s network. Fuel is valued at Azerbaijan’s retail diesel price over 250 weekdays, and dollars at 1.70 manat. A pilot with a bus operator would measure the real figures. [How sure are these numbers?](#how-sure-are-the-numbers)</sub>

![Every modelled bus on Baku’s 201 routes moving through one hour, coloured by how its frequency was estimated.](animations/buses.gif)

*An hour on Baku’s buses as Line models them, with about 1,670 buses on the road at once. Blue buses run at a frequency based on passenger counts. Orange buses run at a frequency assumed from the type of route, because Baku’s timetables are not published.*

## The problem: bus routes grow by habit, and habit is expensive

Most bus networks were never designed as a whole. Routes are added one at a time over the years, until they overlap, wander and double back. Baku’s map shows what that costs.

- **Few direct routes.** Only 29 of the 201 routes take a fairly direct path, within 1.4 times the straight-line distance between their two ends. Another 19 are loops.
- **Long detours.** 271 detours add 939 km of driving each time every route runs one trip in each direction. In 217 of them, everyone who lives near the detour already has another route within 400 metres.
- **Crowded streets.** On 21 stretches of road, 71 km in all, eight or more routes share every street.
- **Riders change faster than the map.** In the ten weekdays after metro works cut the line between 28 May and Nizami stations in August 2026, BakuBus counted 107,351 more boardings (people getting on a bus) each weekday than in the ten weekdays before. Five new express routes took 45% of that rise. [Counts and dates](docs/data.md#when-the-data-is-from)

![Daily BakuBus boardings and metro entries from January to September 2026 on the Baku map, with a chart of both totals.](animations/riders.gif)

*Nine months of real passenger counts, day by day. Line widths show how many people got on each BakuBus route, circles show entries at each metro station, and the chart tracks both totals.*

Every extra kilometre burns fuel. A bus spent on an overlap could be serving a route where people wait half an hour. Yet the data a planner needs to fix this is mostly not public. Baku’s timetables, bus positions and records of where riders travel are not published.

## The fix: test every change on a model of the city before a bus moves

Line builds a model of the whole network from data anyone can download. It uses the transport agency’s map of routes and stops, a population map, the places people travel to (schools, hospitals, shops and offices), metro entries and BakuBus’s daily passenger counts. Then it tries the changes that other cities made when they redesigned their networks:

- merge routes that share almost all their stops,
- straighten detours,
- remove stops that stand very close together,
- drop routes that almost nobody uses,
- move buses from routes where they help little to routes where people wait longest.

Line keeps a change only if it shortens the average trip. A trip runs from the front door to the destination and counts the walk, the wait, the ride and any change of bus. Line never drops a route with 1,000 or more counted boardings a day, and it limits how many people can lose a nearby stop.

![The Baku map replays the 27 changes the search kept, one at a time, with a chart of the average trip time.](animations/redesign.gif)

*The search replayed, one change at a time. Red shows what a change takes away, blue and green what takes its place, and the chart tracks the average trip.*

In Baku the search kept 27 changes: 5 mergers, 3 dropped routes, 14 straightened detours, one round of thinning out stops that stand too close together, and 4 rounds of moving buses. Routes go from 201 to 193, and stops from 3,456 to 3,105. [Every change and its reason](output/redesign/changes.csv)

![Stops across Baku light up as a rider starting at Q.Qarayev pr. 102 could reach them, minute by minute for two hours.](animations/travel-time.gif)

*Every trip is counted from door to door. Starting at Q.Qarayev pr. 102, the stop with the most routes (27), each stop lights up when a rider could reach it, waiting and changing buses included. Within two hours, 3,187 of the 3,456 stops can be reached.*

## The result in Baku: AZN 7.27 million of fuel a year, or faster trips with the same buses

A city can use the same redesign in two ways.

| On a modelled weekday | Today | **Option 1:** keep every bus | **Option 2:** same trip times, fewer buses |
|---|---:|---:|---:|
| Average trip, door to door | 51.9 min | **51.0 min** | 51.8 min |
| Riders’ time for every 100,000 trips | 124,703 h | **123,435 h** | 124,615 h |
| Buses needed | 2,015 | 2,017 | **1,796** |
| Hours of bus driving | 28,327 | 28,327 | **25,007** |
| Fuel, counted as litres of diesel | 226,592 | 226,708 | **200,140** |
| CO₂ from exhausts | 605 t | 605 t | **534 t** |

<sub>Trip times are for trips that can be made within two hours by bus and on foot.</sub>

**Option 1 gives the gain to riders.** Every 100,000 trips take about 1,270 hours less, with the same buses and about the same fuel. **Option 2 gives the gain to the budget.** Trips stay as fast as today with 219 fewer buses, 26,452 fewer litres of diesel and 71 fewer tonnes of CO₂ every weekday. [Before and after in full](output/redesign/impact.csv) · [How the model works](docs/methodology.md)

![Option 2 saves 26,452 litres a weekday: 7,274,223 AZN and 17,657 tonnes of CO₂ over 250 weekdays.](animations/fuel-value.png)

Over 250 weekdays at Azerbaijan’s retail diesel price of AZN 1.10 a litre, Option 2 saves **6.6 million litres of fuel worth AZN 7.27 million**, about US$4.3 million. It also keeps **17,657 tonnes of CO₂** out of the air. That is about 12% of the fuel the modelled buses burn today. It is a figure before costs. The real saving depends on what the operator pays for fuel, its mix of diesel, gas and electric buses, and the cost of making the changes. [Priced results](output/baku-priced/impact.csv) · [Diesel price](https://tariff.gov.az/post/bir-sira-mehsul-ve-xidmetler-uzre-guzestler-tetbiq-olunub-qiymetler-mueyyenlesdirilib)

## What planners get: a to-do list, route by route

Line does not stop at one big number. It names the routes and streets to look at first, with the evidence and the risks.

### Run busy routes more often and quiet ones less

Routes **595** (Avtovağzal–Sumqayıt) and **140E** (Koroğlu–Mərdəkan) carry about 2,399 and 3,133 counted boardings on an average September weekday, yet in the model a bus comes only every 30 minutes. The redesign runs them every 24 and 25 minutes. The extra buses come from routes such as **50** and **54**, which go from a bus every 10 minutes to about every 24. Neither route has passenger counts, so count their riders before moving a bus. [All 201 routes](output/redesign/routes.csv)

![Two hours of departures: route 595 goes from 4 to 5 buses and route 54 from 12 to 5.](animations/departure-clock.png)

### Merge routes that share almost every stop

**114B** shares 92% of its stops with **114A**. Merging the two leaves nobody without a stop within 500 metres. **210** shares even more, 93% of its stops with **215**, yet merging those two leaves about **495 people** without a stop within 500 metres. Line shows both results, so planners can count riders at the affected stops before they decide. Across the whole redesign, a few more trips need two or more changes of bus, 17.5% instead of 16.6%. [Change by change](output/redesign/changes.csv) · [What to check before acting](docs/results.md#check-these-before-acting)

### Fix the walk to the stop

Planners often count everyone within a 400-metre circle of a stop, about a five-minute walk, as served. Around Gənclik metro, that circle puts every resident near a stop. Walking along real streets and paths, only **62%** are, which leaves about **12,700 people** with a longer walk than the map suggests.

![Around Gənclik metro, every resident is within 400 metres of a bus stop in a straight line, but only 62% when walking along streets.](animations/ganjlik-walk.png)

**Avtovağzal** falls from 87% to 50%, and **Qara Qarayev** from 100% to 65%. These three areas have the largest gaps of the 27 areas around metro stations. They are the first places to check on foot for missing paths, hard crossings or a better place for a stop. [All 27 areas](output/station_access.csv) · [Calculation](station_access.py)

![Share of Baku residents near a bus stop at five distances, by straight line and by walking: 66% and 45% at 400 metres.](animations/walking-access.png)

Across the city, 66% of residents live inside a 400-metre circle around a stop, but only 45% within a 400-metre walk. That means **650,410 people** look close to a stop on the map but are not. [Walking distances](output/robustness/coverage_walk.csv)

### Connect bikes and buses

Only **170 of Baku’s 3,456 bus stops** are within 100 metres of a bicycle lane. Of the 185 bicycle parking points, 106 are within 100 metres of a bus stop. [Bicycle results](output/bicycle/summary.json)

![Central Baku’s bicycle lanes over the bus routes, with the bus stops near a lane and the parking points.](animations/bicycle.png)

## Not just Baku: a better network in all 26 cities tested

Line ran the same search with the same settings on 25 more cities on five continents. Each one was read from the open timetable file that its transport agency, its city or volunteer mappers publish. Baku was run again from its own file. **In every city, Line found a network with shorter trips for the same buses.** In the middle city, the average trip got 2.91 minutes shorter, with a range from 0.76 minutes in Kyiv to 8.32 in Trujillo. If each city keeps today’s trip times instead, the middle city needs only 77% of its buses.

| City | Minutes saved per trip, same buses | Buses freed, same trip times | Fuel saved per weekday |
|---|---:|---:|---:|
| Québec City, Canada | 7.00 | 94 of 270 | 8,320 L |
| Palermo, Italy | 4.62 | 78 of 231 | 6,867 L |
| Dublin, Ireland | 3.32 | 187 of 706 | 18,011 L |
| Christchurch, New Zealand | 3.26 | 41 of 165 | 4,404 L |
| Riga, Latvia | 2.98 | 35 of 185 | 4,049 L |
| Kuala Lumpur, Malaysia | 1.89 | 101 of 400 | 11,348 L |
| Austin, USA | 0.88 | 49 of 266 | 5,066 L |
| Kyiv, Ukraine | 0.76 | 83 of 457 | 6,215 L |

In the 23 networks whose operators or cities publish them, the savings add up to **1,470 of 7,375 buses (20%), 140,079 litres of fuel and 374 tonnes of CO₂ every weekday**. Over 250 weekdays, as in the Baku example, that would be about **35 million litres and 93,500 tonnes of CO₂ a year**. The other three networks, in Accra, Addis Ababa and Trujillo, were mapped by volunteers, and how often their buses run is only a rough estimate. Outside Baku the model estimates passenger numbers instead of counting them, so each city’s result is a starting point to check with its operator. [All 26 cities](docs/world.md) · [Results table](output/world/cities.csv)

## How sure are the numbers?

- **The gain holds on new trips.** The search chose its changes using one sample of trips. On 10 other samples, the redesign saved time every time, 0.68 to 0.81 minutes a trip, counting any trip over two hours as two hours. Under 14 different assumptions, such as the cost of changing buses or how far people will walk, it still saved 0.46 to 0.89 minutes. [Robustness results](docs/results.md#how-robust-the-results-are)
- **Nobody has to lose their stop.** A stricter run, in which no one loses a stop within 500 metres, saves just as much: 0.77 minutes against 0.76.
- **The method checks out.** On the standard test networks that researchers use, Line reproduces the published scores exactly. [Benchmark](docs/benchmark.md)
- **Anyone can check it.** All the code, data and results are public. Every number on this page can be rebuilt from this repository, and the same commands always give the same result. [Reproduce the study](docs/getting-started.md)

What still needs real data, which a pilot would bring:

- Baku publishes how often buses run for only one route. For the others, Line estimates it from passenger counts (55 routes) or from the type of route (145 routes).
- The model estimates where people travel. It ranks routes by number of passengers moderately well, with a score of about 0.53 where 1 would be perfect. Passenger counts exist only for BakuBus routes.
- The metro, crowding on buses and walks along real streets are not yet part of every modelled trip. [Limits and next steps](docs/roadmap.md)

## Built to spread: thousands of cities already publish the data Line reads

Line reads GTFS, the open file format in which transport agencies publish their timetables. On 21 November 2026 the Mobility Database, a public catalogue of these files, listed 2,916 active feeds. The 25 cities above were run straight from files anyone can download.

- **Cheap to run.** Line needs nothing but Python. Baku’s whole redesign runs in about two minutes on a laptop.
- **Works where data is thin.** Many cities publish a map and little else. Line starts from what is public and gets more accurate with every timetable, GPS trace or passenger count a city adds.
- **Open to inspection.** Planners, operators and the public can see every assumption, which makes the results easier to trust and to discuss.
- **The right moment.** Baku is redesigning its bus network now. Its transport agency began launching a new network in January 2026.

## Fund the first pilot

Line is ready for its first test on real streets. Two things would make that happen:

1. **Funding**, from a grant or an investor, for a pilot with one bus operator, and to turn the research code into a planning tool that a city team can use without a programmer.
2. **A bus operator or city** willing to share timetables, GPS data, passenger counts and fuel records for one corridor, a group of routes along one main road.

The pilot would run in three steps.

1. **Agree on the starting point.** Check the model against the operator’s own timetables, GPS data, passenger counts and fuel bills on one corridor. Agree with planners and riders’ groups which stops must stay and the least service each route must keep.
2. **Test one change on the street.** Review a proposed change with dispatchers and drivers and walk the streets it affects. Before anything changes, agree on the dates to measure and a similar corridor to compare with.
3. **Measure the result.** Compare waiting times, trip times, crowding, walking distances, kilometres and fuel spent against the comparison corridor, then subtract the costs. That record decides whether to expand.

Funding would also fill the gaps listed above by adding the metro, crowding on buses and real walking routes to every modelled trip.

The proposed business model is a paid study of one corridor, then a yearly planning licence if the operator keeps using it. The pilot would test prices. Noncommercial use of Line stays free with credit, and commercial use needs the author’s written permission ([Licensing](#licensing)).

**Contact Ismat Samadov** at [ismetsemedov@gmail.com](mailto:ismetsemedov@gmail.com) or [open an issue](https://github.com/ismatsamadov/line/issues).

## Who is behind Line

Line is the work of **Ismat Samadov**, an independent researcher in Baku. So far it has produced:

- **A research paper**, posted as a [preprint](https://doi.org/10.31224/8632) and submitted to the journal *Public Transport*.
- **Open code, data and results**, archived on [Zenodo](https://doi.org/10.5281/zenodo.23604370), with the Baku map data on [Kaggle](https://doi.org/10.34740/KAGGLE/DSV/21173689) and the 26-city files on [Hugging Face](https://huggingface.co/datasets/ismatsamadov/route-efficiency-cities).
- **Azerbaijan’s first bus feed in the Mobility Database** ([mdb-3629](https://mobilitydatabase.org/feeds/gtfs/mdb-3629)), the world catalogue of open transit data.
- **A free route planner** for Baku riders, built on the same repaired map ([birjob.com](https://www.birjob.com/aletler/avtobus-marsrutu), in Azerbaijani).
- **Two articles** for a general audience: [What Baku’s own open data says about its bus routes](https://ismatsamadov.medium.com/what-bakus-own-open-data-says-about-its-bus-routes-5484f90fa205) ([BirJob](https://www.birjob.com/blog/baku-bus-routes-efficiency-open-data)) and [The bus networks of 26 cities from their open timetables](https://ismatsamadov.medium.com/i-measured-the-bus-networks-of-26-cities-from-their-open-timetables-aae0aabf710a) ([BirJob](https://www.birjob.com/blog/bus-networks-26-cities-open-timetables)).

## Read the research

[Research paper](paper/manuscript.md) · [Preprint](https://doi.org/10.31224/8632) · [How the model works](docs/methodology.md) · [Full results](docs/results.md) · [Results across 26 cities](docs/world.md) · [Reproduce the study](docs/getting-started.md) · [How the pictures are made](docs/code.md#the-animations) · [All documentation](docs/README.md)

## Licensing

Noncommercial use is free with credit. Commercial use requires the author’s written permission. The code and settings use the PolyForm Noncommercial licence. The article, figures and the author’s contributions to the data and results use CC BY-NC 4.0. Third-party data retain their source terms, including © OpenStreetMap contributors (ODbL) and Kontur Population (CC BY). AYNA’s map is a research snapshot with no published licence. [Full terms and notices](LICENSE) · [Source credits](data/SOURCES.md) · [Citation](CITATION.cff)
