# Ecosystem Simulation

A C++ ecosystem simulation using SFML graphics library. This project simulates a simple ecosystem with plants, herbivores, and carnivores interacting in a tile-based world.

## Requirements

- C++17 or later
- SFML 2.5 or later
- CMake 3.10 or later
- A C++ compiler (GCC/MinGW-w64/MSVC)

## Building the Project

### Using MSYS2 UCRT64

1. Install required packages:
```bash
pacman -S mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-cmake mingw-w64-ucrt-x86_64-ninja mingw-w64-ucrt-x86_64-sfml
```

2. Build the project:
```bash
mkdir build
cd build
cmake -G "Ninja" ..
ninja
```

3. Run the simulation:
```bash
./EcoSim.exe
```

## Features

- Tile-based world with different terrain types (grass, water, rock, fertile)
- Multiple species (plants, herbivores, carnivores)
- Interactive tools for modifying the environment
- Real-time simulation of ecosystem dynamics
- Mini-map for navigation

## Controls

- Left-click to use the selected tool
- Right-click on mini-map to reset view
- Use tools to add water, spawn creatures, and modify the environment