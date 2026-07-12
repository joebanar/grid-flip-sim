# Grid Flip Simulation

A cellular automaton-based simulation that visualizes the spread and evolution of states across a grid, with probabilistic flipping mechanics and configurable parameters.

## Overview

Grid Flip Simulation is an interactive Pygame-based application that simulates how cells on a grid transition between states. Starting from a seed position (typically the center), cells can "flip" to a new state based on proximity to already-flipped cells, with configurable probabilities and cooldown periods.

## Motivation

I'll be honest, I was struggling to come up with a Project to make. But then I remembered this weird program that was preinstalled on my family's first PC that did something similar to this. So I decided to make something to recreate what I could remember of it.

## Features

- **Interactive Configuration Screen**: Configure grid size, colors, flip probability, cooldown periods, and generation limits before starting the simulation
- **Real-time Visualization**: Watch the simulation unfold on a grid with customizable colors for each state
- **Configurable Spread Mechanics**: 
  - Adjust the probability of cells flipping when adjacent to an active cell
  - Set cooldown periods to control the rate of state changes
  - Define starting positions for the seed state
- **Generation Tracking**: Monitor simulation progress with generation counters
- **Easy Restart**: Press 'C' during simulation to return to configuration screen, or ESC to exit

## Requirements

- Python 3.7+
- Pygame

## Quick Start

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install pygame
   ```

## Usage

Run the simulation:

```bash
python main.py
```

### Workflow

1. **Configuration Screen**: Set your simulation parameters:
   - Grid dimensions (size_x, size_y)
   - Cell colors for different states
   - Flip chance (0.0 to 1.0)
   - Flip cooldown (in seconds)
   - Generation length and maximum generations
   - Starting position

2. **Simulation**: Watch the grid evolve in real-time
   - Press **C** to return to the configuration screen and restart
   - Press **ESC** or close the window to exit

## Project Structure

- **main.py**: Entry point; handles the main loop and transitions between config and simulation screens
- **app.py**: Main application class that manages the simulation rendering and event handling
- **simulation.py**: Core grid simulation engine with cellular automaton logic
- **cell.py**: Individual cell class representing grid elements with state and cooldown tracking
- **config_screen.py**: Configuration UI for setting up simulation parameters
- **config.py**: Data structures for simulation configuration
- **constants.py**: Game constants (cell size, FPS, etc.)

## How It Works

1. The simulation initializes a grid of cells in state 0 (inactive)
2. A seed cell is activated at the starting position (state 1)
3. Each simulation step:
   - Inactive cells adjacent to active cells have a chance to flip
   - Successfully flipped cells enter state 1
   - Cells that don't flip are placed on cooldown to prevent immediate re-flipping
4. The simulation continues until the maximum generation count is reached or the user stops it

## Controls

| Key     | Action                          |
| ------- | ------------------------------- |
| ESC     | Exit simulation and application |
| C       | Return to configuration screen  |
| Close   | Exit application                |

## Configuration Parameters

- **size_x / size_y**: Dimensions of the simulation grid
- **color_1 / color_2**: RGB tuples for the two cell states
- **flip_chance**: Probability (0.0-1.0) that an adjacent cell flips per step
- **flip_cooldown**: Seconds before a failed flip can be attempted again
- **generation_length**: Time interval for each generation update
- **max_generations**: Maximum number of generations to simulate (None for infinite)
- **beginning_position**: Where to seed the initial active cell ("center", "edge", or "random")

## Contributing

Contributions are welcome!

If you'd like to contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Test your changes.
5. Open a Pull Request.

Please keep changes focused and include tests when appropriate.
