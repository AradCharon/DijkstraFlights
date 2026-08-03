# ✈️ Flight Route Optimizer

A professional flight route optimization system that models a real-world airline network as a **weighted graph** and finds optimal flight paths using advanced shortest path algorithms.

The project focuses on applying graph theory, algorithm design, data processing, and software engineering principles to build a complete route optimization application.

Unlike simple algorithm demonstrations, this project integrates:

- Real-world aviation data processing
- Graph-based network modeling
- Shortest path optimization
- Algorithm performance benchmarking
- Interactive route visualization
- Modular software architecture

The system allows users to search airports, calculate optimal flight routes, compare shortest path algorithms, and visualize discovered routes on an interactive world map.

---

# 📸 Project Preview

## Main Menu

![Main Menu](assets/screenshots/main.png)

---

## Route Search Result

![Route Search Result 1](assets/screenshots/route_result1.png)

![Route Search Result 2](assets/screenshots/route_result2.png)

---

## Algorithm Benchmark

![Algorithm Benchmark](assets/screenshots/benchmark.png)

---

## Interactive Route Map

![Route Map](assets/screenshots/route_map.png)

---

# 📖 Overview

Flight Route Optimizer represents the global flight network as a **directed weighted graph**.

Each airport is modeled as a graph node, while each flight connection is represented as an edge containing:

- Source airport
- Destination airport
- Geographic distance
- Airline information

The main objective is to find the shortest possible route between two airports based on geographic distance.

Example:

```
IKA → DXB → LHR → JFK
```

The application calculates the optimal path while providing:

- Total travel distance
- Flight segments
- Airline information
- Algorithm statistics
- Interactive visualization

---

# 🌍 Data Source

The flight network data used in this project is based on the public:

## OpenFlights Database

https://openflights.org/data.html

OpenFlights provides worldwide aviation data including:

- Airport information
- IATA and ICAO codes
- Airport coordinates
- Cities and countries
- Airline routes
- Airline codes

The original dataset was processed and converted into structured JSON files:

```
data/
├── airports.json
├── flights.json
└── airlines.json
```

These files are used by the application to build the complete flight graph.

---

# ✨ Features

## ✈ Flight Route Optimization

Finds the optimal route between two airports using shortest path algorithms.

Features:

- Airport selection system
- Search by:
    - IATA code
    - Airport name
    - City
    - Country
- Route reconstruction
- Distance calculation
- Flight segment information

---

## 🧠 Shortest Path Algorithms

The project implements and compares two fundamental graph algorithms:

- Dijkstra Algorithm
- A* Search Algorithm

Both algorithms solve the same shortest path problem but use different strategies.

---

# 🧮 Graph Model

The flight network is modeled as a weighted graph:

```
G = (V, E)
```

where:

## Vertices (V)

Represent airports.

Example:

```
ATL
LHR
IKA
JFK
```

Each airport contains:

- IATA code
- ICAO code
- Name
- City
- Country
- Latitude
- Longitude

---

## Edges (E)

Represent flight routes.

Each edge contains:

- Source airport
- Destination airport
- Distance
- Airline code
- Airline name

The edge weight is:

```
weight = geographic distance
```

Distance is calculated using geographic coordinates.

---

# 🚀 Algorithms

# 1. Dijkstra Algorithm

## Overview

Dijkstra's algorithm is a classic shortest path algorithm used for finding the minimum-cost path between nodes in a weighted graph.

It guarantees the optimal solution when all edge weights are non-negative.

In this project:

- Nodes represent airports
- Edges represent flight routes
- Edge weights represent flight distances

---

## How It Works

The algorithm maintains:

```
distance[node]
```

which stores the currently known shortest distance from the starting airport.

Initially:

```
distance[start] = 0
```

and all other distances are:

```
∞
```

At each step:

1. Select the airport with the smallest known distance.
2. Explore all connected flights.
3. Update neighboring airports if a shorter route is found.

This process continues until the destination airport is reached.

---

## Complexity Analysis

For a graph with:

```
V = number of airports
E = number of flight routes
```

Using a priority queue:

Time Complexity:

```
O((V + E) log V)
```

Space Complexity:

```
O(V)
```

---

# 2. A* Search Algorithm

## Overview

A* is an optimized shortest path algorithm that improves search efficiency by using additional information about the destination.

It combines:

```
f(n) = g(n) + h(n)
```

where:

## g(n)

The actual cost from the start node to the current node.

In this project:

```
g(n) = traveled distance
```

---

## h(n)

The estimated cost from the current node to the destination.

The heuristic is calculated using geographic distance between airports.

This allows A* to prioritize nodes that are closer to the destination.

---

## Why A* is Faster

Unlike Dijkstra:

Dijkstra explores the network without knowing the direction of the destination.

A* uses geographical information to guide the search.

Therefore:

- Fewer nodes are visited
- Faster execution
- Same optimal result

---

## Complexity Analysis

Average complexity:

```
O(E)
```

with heuristic guidance.

Worst case:

```
O((V + E) log V)
```

Space complexity:

```
O(V)
```

---

# ⚖ Algorithm Comparison

The project includes a benchmarking system that compares:

- Execution time
- Visited nodes
- Route cost
- Number of nodes in final path
- Number of flight segments

Example:

```
Algorithm   Time       Visited     Cost

Dijkstra    0.007s     1632        11096 km

A*          0.001s     61          11096 km
```

The result demonstrates how heuristic-based search can significantly reduce exploration while maintaining optimality.

---

# 🏗 Software Architecture

The project follows a modular architecture:

```
FlightRouteOptimizer/
│
├── assets/
│   └── screenshots/
│       ├── main.png
│       ├── route_result1.png
│       ├── route_result2.png
│       ├── benchmark.png
│       └── route_map.png
│
├── data/
│   ├── airports.json
│   ├── flights.json
│   └── airlines.json
│
├── src/
│   ├── algorithms/
│   │   ├── dijkstra.py
│   │   └── astar.py
│   │
│   ├── core/
│   │   ├── graph.py
│   │   ├── graph_builder.py
│   │   ├── data_loader.py
│   │   └── geo.py
│   │
│   ├── models/
│   │   ├── airport.py
│   │   └── route.py
│   │
│   ├── services/
│   │   └── route_service.py
│   │
│   ├── ui/
│   │   ├── menu.py
│   │   ├── airport_selector.py
│   │   └── route_printer.py
│   │
│   └── visualization/
│       └── map.py
│
├── tests/
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# 🧩 Main Components

## DataLoader

Responsible for:

- Loading JSON datasets
- Validating input data
- Creating structured objects

---

## GraphBuilder

Transforms raw flight data into a graph.

Responsibilities:

- Adding airport nodes
- Creating flight edges
- Calculating distances
- Handling invalid routes

---

## Graph

Core graph representation.

Provides:

- Airport storage
- Route management
- Neighbor searching
- Graph statistics

---

## Route Service

Provides high-level route searching functionality.

Handles:

- Algorithm selection
- Path reconstruction
- Result preparation

---

# 🗺 Interactive Map Visualization

The project generates interactive route maps using:

## Folium

The generated output is an HTML file:

```
route_map.html
```

which can be opened directly in a browser.

The map includes:

- Real world geographic map
- Airport markers
- Flight path lines
- Route segment information
- Airline details
- Distance information
- Interactive popups
- Zoom and navigation controls

Example output:

```
Generated:

route_map.html
```

Opening the file displays the calculated flight path on an interactive world map.

---

# 📊 Benchmark System

The application includes an algorithm benchmarking module.

It measures:

## Execution Time

How long each algorithm requires.

## Visited Nodes

Number of explored airports during search.

## Path Cost

Total route distance.

## Route Complexity

Number of:

- Airports
- Flight segments

This provides practical performance comparison between algorithms.

---

# ⚙ Installation

Clone repository:

```bash
git clone https://github.com/AradCharon/FlightRouteOptimizer.git
```

Move into project directory:

```bash
cd FlightRouteOptimizer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 🚀 Running the Application

Run:

```bash
python main.py
```

Main menu:

```
[1] Find Optimal Route

[2] Search Airport

[3] Benchmark Algorithms

[4] Generate Route Map

[0] Exit
```

---

# 🧪 Testing

The project includes automated tests for core components.

Run:

```bash
pytest
```

Tests verify:

- Graph construction
- Algorithm correctness
- Route generation
- Data processing

---

# 🛠 Technologies Used

- Python 3
- Graph Theory
- Dijkstra Algorithm
- A* Search Algorithm
- JSON Data Processing
- Folium
- Rich CLI Framework
- Pytest
- Git
- GitHub

---

# 🎯 Engineering Concepts Demonstrated

This project demonstrates practical experience with:

- Graph data structures
- Weighted graphs
- Shortest path algorithms
- Heuristic search
- Algorithm optimization
- Complexity analysis
- Data pipeline design
- Object-oriented programming
- Modular architecture
- Software testing
- Data visualization

---

# 📚 Technical Learnings

Through this project, I developed deeper understanding of:

- Designing graph-based systems
- Applying classical algorithms to real-world problems
- Comparing algorithm performance experimentally
- Working with real datasets
- Building maintainable software architecture
- Separating data, logic, and presentation layers
- Creating interactive visualizations

---

# 🔮 Future Improvements

Possible future extensions:

- Add airline ticket price optimization
- Support multiple optimization criteria:
  - Distance
  - Time
  - Cost
- Add live flight data integration
- Improve map visualization
- Add weather information
- Add database storage
- Create REST API
- Develop web interface
- Add machine learning based route prediction

---

# 👨‍💻 Author

## Arad Shafiee

Mathematics and Computer Science Student
Amirkabir University of Technology

Interests:

- Artificial Intelligence
- Machine Learning
- Data Mining
- Algorithms
- Software Engineering

GitHub:

[https://github.com/AradCharon](https://github.com/AradCharon)

---

# ⭐ Repository

If you find this project interesting, consider giving it a star ⭐.