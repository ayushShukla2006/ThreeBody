# 🌌 Three-Body Problem Simulator

An interactive Python visualizer for exploring the chaotic dynamics of the three-body problem with real-time parameter adjustment and beautiful visualizations.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Matplotlib](https://img.shields.io/badge/matplotlib-3.5+-orange.svg)

<p align="center">
  <img src="https://img.shields.io/badge/Physics-Gravitational_Dynamics-blueviolet" />
  <img src="https://img.shields.io/badge/Math-Chaos_Theory-red" />
  <img src="https://img.shields.io/badge/Algorithm-Velocity_Verlet-yellow" />
</p>

## 📖 Overview

The three-body problem is one of the most famous unsolved problems in classical mechanics. While Isaac Newton solved the two-body problem in the 1600s, Henri Poincaré proved in the 1890s that no general analytical solution exists for three bodies. This simulator allows you to explore the rich, chaotic dynamics of this system through interactive numerical simulation.

### ✨ Features

- 🎮 **Interactive Controls** - Adjust masses, gravity, time step, and trail length in real-time
- 🌟 **Auto-Scaling View** - Camera automatically follows the action to keep all bodies visible
- 📊 **Real-Time Physics** - Live display of energy, momentum, and center of mass
- 🎨 **Beautiful Dark UI** - Modern interface with color-coded bodies and glowing trails
- 🔄 **Famous Presets** - Includes Figure-8, Triangle, Binary+Planet, and Random configurations
- ⚡ **Accurate Integration** - Uses Velocity Verlet algorithm for energy conservation
- 📈 **Conservation Tracking** - Monitor total energy and momentum to verify simulation accuracy

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.8 or higher
```

### Installation

1. Clone the repository:
```bash
git clone https://github.com/ayushShukla2006/ThreeBody.git
cd ThreeBody
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the simulator:
```bash
python ThreeBody.py
```

## 🎮 Usage

### Controls

**Sliders:**
- **M1, M2, M3** - Adjust the mass of each body (0.1 to 5.0)
- **Gravity** - Change the gravitational constant (0.1 to 3.0)
- **dt** - Time step for numerical integration (0.001 to 0.05)
- **Trail** - Length of orbital trails (10 to 500 points)

**Buttons:**
- **Figure-8** - Load the famous periodic figure-8 orbit
- **Triangle** - Equilateral triangle configuration (Lagrange solution)
- **Binary** - Two heavy stars with a lighter planet
- **Random** - Randomized initial conditions
- **PAUSE/PLAY** - Pause or resume the simulation
- **RESET** - Restart current configuration
- **CLEAR TRAILS** - Clear orbital trails without resetting positions

**Checkbox:**
- **Auto-Scale** - Toggle automatic view adjustment to keep bodies on screen

### Keyboard Shortcuts
- `Space` - Pause/Resume (when window is focused)
- `Esc` - Close the application

## 🌟 Preset Configurations

### Figure-8 Orbit
A remarkable periodic solution discovered by Cris Moore (1993) and rediscovered by Chenciner & Montgomery (2001). Three equal-mass bodies chase each other around a figure-8 path indefinitely.

**Properties:**
- Perfectly periodic
- Equal masses
- Zero total momentum
- Extremely sensitive to initial conditions

### Triangle (Lagrange Solution)
An exact analytical solution where three bodies orbit their common center of mass while maintaining an equilateral triangle formation.

**Properties:**
- Stable for equal masses
- Rotates as a rigid body
- Real-world analogs: Trojan asteroids

### Binary + Planet
A hierarchical system with two heavy stars in close orbit and a lighter planet in a distant orbit.

**Properties:**
- Mimics real binary star systems
- Can be stable or chaotic depending on parameters
- Demonstrates hierarchical dynamics

### Random
Randomly generated initial conditions to explore typical chaotic behavior.

**Properties:**
- Usually unstable
- Demonstrates chaos
- Can result in ejection or collision

## 📐 The Mathematics

### Gravitational Force

The force between two bodies is given by Newton's law of universal gravitation:

```
F = G × (m₁ × m₂) / r²
```

### Equations of Motion

For each body `i`, the acceleration is:

```
aᵢ = Σⱼ≠ᵢ [G × mⱼ × (rⱼ - rᵢ) / |rⱼ - rᵢ|³]
```

### Velocity Verlet Integration

The simulator uses the Velocity Verlet algorithm for accurate, symplectic integration:

```python
# 1. Update positions
x(t+Δt) = x(t) + v(t)×Δt + ½×a(t)×Δt²

# 2. Calculate new accelerations
a(t+Δt) = compute_forces(x(t+Δt))

# 3. Update velocities using average acceleration
v(t+Δt) = v(t) + ½×[a(t) + a(t+Δt)]×Δt
```

This method preserves energy much better than simple Euler integration.

### Conservation Laws

The simulation respects fundamental conservation laws:

- **Energy**: `E = ½Σ(mᵢvᵢ²) - GΣᵢ<ⱼ(mᵢmⱼ/rᵢⱼ)`
- **Momentum**: `p = Σ(mᵢvᵢ)`
- **Angular Momentum**: `L = Σ(mᵢrᵢ × vᵢ)`

Small deviations indicate numerical errors.

## 🔬 Physics Explained

### Why Is It Hard?

The three-body problem is **chaotic**, meaning:
1. **Extreme sensitivity** - Tiny changes in initial conditions lead to vastly different outcomes
2. **No closed-form solution** - Unlike two bodies, there's no formula to predict future positions
3. **Unpredictable long-term** - Even perfect knowledge of the present doesn't guarantee long-term predictions

### What Makes Orbits Stable?

- **Total energy < 0** → System is gravitationally bound
- **Total energy > 0** → Bodies will escape to infinity
- **Specific initial conditions** → Can create periodic or quasi-periodic orbits

### Real-World Applications

- 🌍 **Solar System Dynamics** - Stability of planetary orbits
- 🛰️ **Space Mission Planning** - Lagrange points, gravity assists
- ⭐ **Astrophysics** - Triple star systems, planetary formation
- 🔢 **Chaos Theory** - Fundamental limits of predictability

## 📊 Information Panel

The right panel displays real-time physics data:

**Masses** - Current mass values for each body

**Energy:**
- Kinetic - Energy of motion
- Potential - Gravitational potential energy
- Total - Should remain constant (indicates accuracy)

**Momentum** - Total system momentum magnitude (should stay near zero for most presets)

**Center of Mass** - Should remain stationary with zero initial momentum

**Parameters** - Current simulation settings

**Status** - Current preset and running/paused state

## 🎨 Customization

### Changing Colors

Edit the `colors` array in the `ThreeBodySimulator` class:

```python
self.colors = ['#FF6B6B', '#4ECDC4', '#FFE66D']  # Red, Cyan, Yellow
```

### Adjusting Physics

Modify initial conditions in the `reset()` method:

```python
self.positions = np.array([
    [x1, y1],
    [x2, y2],
    [x3, y3]
])
```

### Window Size

Change the figure size:

```python
fig = plt.figure(figsize=(16, 10))  # Width x Height in inches
```

## 🐛 Troubleshooting

### Bodies Flying Off Screen
- Enable **Auto-Scale** checkbox
- Decrease **Gravity** value
- Increase **Time Step** (dt) slightly
- Try a stable preset like Figure-8

### Simulation Running Too Slow
- Increase **dt** (time step) to 0.02-0.05
- Reduce **Trail** length to 50-100
- Close other applications

### Energy Not Conserved
- Decrease **dt** (try 0.005 or smaller)
- This indicates numerical errors
- Smaller time steps = more accurate

### Bodies Passing Through Each Other
- The code has a minimum distance check (0.01)
- Very close encounters can still cause issues
- This is a limitation of the point-mass approximation

## 🤝 Contributing

Contributions are welcome! Here are some ideas:

- [ ] Add 3D visualization option
- [ ] Implement more presets (Euler's three collinear solutions, Broucke stability orbits)
- [ ] Add Poincaré sections for phase space analysis
- [ ] Export trajectory data to CSV
- [ ] Add collision detection and merging
- [ ] Implement adaptive time stepping
- [ ] Add more numerical integrators (RK4, Leapfrog)
- [ ] Create animated GIF export
- [ ] Add sound effects based on orbital properties

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 🙏 Acknowledgments

- **Henri Poincaré** - For proving the problem's inherent difficulty
- **Cris Moore** - Discovery of the figure-8 solution (1993)
- **Alain Chenciner & Richard Montgomery** - Rediscovery and popularization of figure-8 (2001)
- **Isaac Newton** - For the laws of motion and gravitation
- The scientific computing community for excellent Python libraries

## 📖 References

1. Chenciner, A., & Montgomery, R. (2000). "A remarkable periodic solution of the three-body problem in the case of equal masses". *Annals of Mathematics*, 152(3), 881-901.

2. Poincaré, H. (1890). "Sur le problème des trois corps et les équations de la dynamique". *Acta Mathematica*, 13, 1-270.

3. Šuvakov, M., & Dmitrašinović, V. (2013). "Three Classes of Newtonian Three-Body Planar Periodic Orbits". *Physical Review Letters*, 110(11), 114301.

4. Barrow-Green, J. (1997). *Poincaré and the Three Body Problem*. American Mathematical Society.

## 🔗 Links

- [Wikipedia: Three-body problem](https://en.wikipedia.org/wiki/Three-body_problem)
- [Scholarpedia: Three-body problem](http://www.scholarpedia.org/article/Three_body_problem)
- [Interactive Three-Body Problem (browser)](https://evgenii.com/blog/three-body-problem-simulator/)

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

---

<p align="center">
  Made with ❤️ and Python
</p>

<p align="center">
  <sub>Exploring the beautiful chaos of gravitational dynamics</sub>
</p>