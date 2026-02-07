import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button, CheckButtons
import matplotlib.patches as patches

class ThreeBodySimulator:
    def __init__(self):
        # Gravitational constant (scaled for visualization)
        self.G = 1.0
        
        # Initial masses
        self.masses = np.array([1.0, 1.0, 1.0])
        
        # Initial positions [x, y] for 3 bodies
        self.positions = np.array([
            [-1.0, 0.0],
            [1.0, 0.0],
            [0.0, 1.0]
        ])
        
        # Initial velocities [vx, vy] for 3 bodies
        self.velocities = np.array([
            [0.0, -0.5],
            [0.0, 0.5],
            [0.5, 0.0]
        ])
        
        # Simulation parameters
        self.dt = 0.01
        self.trail_length = 200
        self.auto_scale = True
        
        # History for trails
        self.history = [[] for _ in range(3)]
        
        # Colors for each body
        self.colors = ['#FF6B6B', '#4ECDC4', '#FFE66D']
        
        # View bounds
        self.view_margin = 0.5
        
    def compute_acceleration(self):
        """Compute gravitational acceleration for all bodies"""
        accelerations = np.zeros_like(self.positions)
        
        for i in range(3):
            for j in range(3):
                if i != j:
                    # Vector from body i to body j
                    r_vec = self.positions[j] - self.positions[i]
                    r_mag = np.linalg.norm(r_vec)
                    
                    # Prevent division by zero
                    if r_mag > 0.01:
                        # Gravitational acceleration
                        acc = self.G * self.masses[j] * r_vec / (r_mag ** 3)
                        accelerations[i] += acc
        
        return accelerations
    
    def step(self):
        """Perform one simulation step using Velocity Verlet integration"""
        # Compute current accelerations
        acc = self.compute_acceleration()
        
        # Update positions
        self.positions += self.velocities * self.dt + 0.5 * acc * self.dt**2
        
        # Compute new accelerations
        new_acc = self.compute_acceleration()
        
        # Update velocities
        self.velocities += 0.5 * (acc + new_acc) * self.dt
        
        # Store positions for trails
        for i in range(3):
            self.history[i].append(self.positions[i].copy())
            if len(self.history[i]) > self.trail_length:
                self.history[i].pop(0)
    
    def get_view_bounds(self):
        """Calculate appropriate view bounds based on current positions"""
        if self.auto_scale:
            # Get all positions including trail history
            all_points = list(self.positions)
            for history in self.history:
                if len(history) > 0:
                    all_points.extend(history)
            
            if len(all_points) > 0:
                all_points = np.array(all_points)
                x_min, x_max = all_points[:, 0].min(), all_points[:, 0].max()
                y_min, y_max = all_points[:, 1].min(), all_points[:, 1].max()
                
                # Add margin
                x_range = max(x_max - x_min, 1.0)
                y_range = max(y_max - y_min, 1.0)
                
                x_center = (x_max + x_min) / 2
                y_center = (y_max + y_min) / 2
                
                max_range = max(x_range, y_range)
                margin = max_range * self.view_margin
                
                return (x_center - max_range/2 - margin, x_center + max_range/2 + margin,
                        y_center - max_range/2 - margin, y_center + max_range/2 + margin)
        
        return (-3, 3, -3, 3)
    
    def reset(self, preset='figure-8'):
        """Reset to a preset configuration"""
        if preset == 'figure-8':
            # Famous figure-8 solution
            self.positions = np.array([
                [-0.97000436, 0.24308753],
                [0.97000436, -0.24308753],
                [0.0, 0.0]
            ])
            self.velocities = np.array([
                [0.4662036850, 0.4323657300],
                [0.4662036850, 0.4323657300],
                [-0.93240737, -0.86473146]
            ])
            self.masses = np.array([1.0, 1.0, 1.0])
            
        elif preset == 'triangle':
            # Equilateral triangle
            self.positions = np.array([
                [-1.0, 0.0],
                [1.0, 0.0],
                [0.0, 1.732]
            ])
            self.velocities = np.array([
                [0.0, -0.5],
                [0.0, 0.5],
                [0.5, 0.0]
            ])
            self.masses = np.array([1.0, 1.0, 1.0])
            
        elif preset == 'binary':
            # Binary star with planet
            self.positions = np.array([
                [-0.5, 0.0],
                [0.5, 0.0],
                [0.0, 2.0]
            ])
            self.velocities = np.array([
                [0.0, -0.8],
                [0.0, 0.8],
                [1.2, 0.0]
            ])
            self.masses = np.array([2.0, 2.0, 0.5])
            
        elif preset == 'random':
            # Random configuration
            self.positions = np.random.randn(3, 2) * 1.5
            self.velocities = np.random.randn(3, 2) * 0.3
            self.masses = np.random.uniform(0.5, 2.0, 3)
        
        # Clear history
        self.history = [[] for _ in range(3)]

def main():
    sim = ThreeBodySimulator()
    
    # Create figure with better layout
    plt.style.use('dark_background')
    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor('#1a1a1a')
    
    # Create grid layout
    gs = fig.add_gridspec(4, 3, left=0.05, right=0.98, top=0.95, bottom=0.05,
                          hspace=0.3, wspace=0.3, height_ratios=[3, 0.3, 0.3, 0.3])
    
    # Main plot - larger and centered
    ax = fig.add_subplot(gs[0, :2])
    ax.set_facecolor('#0a0a0a')
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.2, linestyle='--', color='#444444')
    ax.set_xlabel('X Position', fontsize=11, color='white')
    ax.set_ylabel('Y Position', fontsize=11, color='white')
    ax.set_title('Three-Body Problem - Orbital Simulation', fontsize=14, 
                 fontweight='bold', color='white', pad=15)
    ax.tick_params(colors='white')
    
    # Info panel on the right
    info_ax = fig.add_subplot(gs[0, 2])
    info_ax.set_facecolor('#1a1a1a')
    info_ax.axis('off')
    info_text = info_ax.text(0.05, 0.98, '', fontsize=9, verticalalignment='top',
                            family='monospace', color='#cccccc')
    
    # Initialize plot elements
    bodies = []
    trails = []
    body_labels = []
    
    for i in range(3):
        # Body markers - larger and with glow effect
        body, = ax.plot([], [], 'o', markersize=15, color=sim.colors[i], 
                       markeredgecolor='white', markeredgewidth=1.5, zorder=5)
        bodies.append(body)
        
        # Trails with gradient effect
        trail, = ax.plot([], [], '-', alpha=0.7, linewidth=2.5, color=sim.colors[i])
        trails.append(trail)
        
        # Body labels
        label = ax.text(0, 0, f'{i+1}', fontsize=8, color='white', 
                       ha='center', va='center', fontweight='bold', zorder=6)
        body_labels.append(label)
    
    # Legend with custom styling
    legend_elements = [plt.Line2D([0], [0], marker='o', color='w', 
                                  markerfacecolor=sim.colors[i], markersize=10,
                                  label=f'Body {i+1} (m={sim.masses[i]:.1f})', 
                                  linestyle='None') for i in range(3)]
    legend = ax.legend(handles=legend_elements, loc='upper left', 
                      framealpha=0.8, fancybox=True, shadow=True)
    legend.get_frame().set_facecolor('#2a2a2a')
    
    # Control panel title
    controls_title = fig.text(0.05, 0.35, 'CONTROLS', fontsize=12, 
                             fontweight='bold', color='#4ECDC4')
    
    # Sliders with better positioning and styling
    slider_color = '#4ECDC4'
    slider_width = 0.22
    slider_height = 0.018
    
    # Mass sliders - left column
    mass_sliders = []
    for i in range(3):
        y_pos = 0.30 - i*0.050
        ax_mass = plt.axes([0.06, y_pos, slider_width, slider_height], 
                          facecolor='#2a2a2a')
        slider = Slider(ax_mass, f'M{i+1}', 0.1, 5.0, valinit=sim.masses[i], 
                       color=sim.colors[i], track_color='#1a1a1a')
        slider.label.set_color('white')
        slider.label.set_fontsize(10)
        slider.valtext.set_color('white')
        slider.valtext.set_fontsize(9)
        mass_sliders.append(slider)
    
    # Other sliders - right column
    slider_right_x = 0.33
    
    # Gravitational constant slider
    ax_g = plt.axes([slider_right_x, 0.30, slider_width, slider_height], 
                    facecolor='#2a2a2a')
    g_slider = Slider(ax_g, 'Gravity', 0.1, 3.0, valinit=sim.G,
                     color=slider_color, track_color='#1a1a1a')
    g_slider.label.set_color('white')
    g_slider.label.set_fontsize(10)
    g_slider.valtext.set_color('white')
    g_slider.valtext.set_fontsize(9)
    
    # Time step slider
    ax_dt = plt.axes([slider_right_x, 0.250, slider_width, slider_height], 
                     facecolor='#2a2a2a')
    dt_slider = Slider(ax_dt, 'dt', 0.001, 0.05, valinit=sim.dt,
                      color=slider_color, track_color='#1a1a1a')
    dt_slider.label.set_color('white')
    dt_slider.label.set_fontsize(10)
    dt_slider.valtext.set_color('white')
    dt_slider.valtext.set_fontsize(9)
    
    # Trail length slider
    ax_trail = plt.axes([slider_right_x, 0.20, slider_width, slider_height], 
                       facecolor='#2a2a2a')
    trail_slider = Slider(ax_trail, 'Trail', 10, 500, valinit=sim.trail_length, 
                         valstep=10, color=slider_color, track_color='#1a1a1a')
    trail_slider.label.set_color('white')
    trail_slider.label.set_fontsize(10)
    trail_slider.valtext.set_color('white')
    trail_slider.valtext.set_fontsize(9)
    
    # Preset buttons - better organized
    presets_title = fig.text(0.65, 0.35, 'PRESETS', fontsize=12, 
                            fontweight='bold', color='#FFE66D')
    
    button_width = 0.12
    button_height = 0.035
    button_spacing = 0.045
    
    buttons_data = [
        ('Figure-8', '#FF6B6B', 0.65, 0.30),
        ('Triangle', '#4ECDC4', 0.78, 0.30),
        ('Binary', '#FFE66D', 0.65, 0.30 - button_spacing),
        ('Random', '#95E1D3', 0.78, 0.30 - button_spacing),
    ]
    
    button_axes = {}
    buttons = {}
    
    for name, color, x, y in buttons_data:
        ax_btn = plt.axes([x, y, button_width, button_height], 
                         facecolor=color)
        btn = Button(ax_btn, name, color=color, hovercolor='white')
        btn.label.set_fontweight('bold')
        btn.label.set_color('#1a1a1a')
        button_axes[name] = ax_btn
        buttons[name] = btn
    
    # Control buttons
    ax_pause = plt.axes([0.65, 0.14, button_width, button_height], 
                       facecolor='#FF6B6B')
    btn_pause = Button(ax_pause, 'PAUSE', color='#FF6B6B', hovercolor='#ff8888')
    btn_pause.label.set_fontweight('bold')
    btn_pause.label.set_color('white')
    
    ax_reset = plt.axes([0.78, 0.14, button_width, button_height], 
                       facecolor='#4ECDC4')
    btn_reset = Button(ax_reset, 'RESET', color='#4ECDC4', hovercolor='#6fdfdb')
    btn_reset.label.set_fontweight('bold')
    btn_reset.label.set_color('white')
    
    ax_clear = plt.axes([0.65, 0.10, button_width, button_height], 
                       facecolor='#FFE66D')
    btn_clear = Button(ax_clear, 'CLEAR TRAILS', color='#FFE66D', hovercolor='#fff099')
    btn_clear.label.set_fontweight('bold')
    btn_clear.label.set_color('#1a1a1a')
    
    # Auto-scale checkbox
    ax_check = plt.axes([0.78, 0.10, 0.12, 0.03], facecolor='#1a1a1a')
    check = CheckButtons(ax_check, ['Auto-Scale'], [sim.auto_scale])
    for label in check.labels:
        label.set_color('white')
        label.set_fontsize(9)
    
    paused = [False]
    current_preset = ['figure-8']
    
    def update_info():
        """Update info text"""
        # Calculate total energy (kinetic + potential)
        ke = 0
        for i in range(3):
            v_mag = np.linalg.norm(sim.velocities[i])
            ke += 0.5 * sim.masses[i] * v_mag**2
        
        pe = 0
        for i in range(3):
            for j in range(i+1, 3):
                r = np.linalg.norm(sim.positions[i] - sim.positions[j])
                if r > 0.01:
                    pe -= sim.G * sim.masses[i] * sim.masses[j] / r
        
        total_energy = ke + pe
        
        # Calculate center of mass
        total_mass = np.sum(sim.masses)
        com = np.sum(sim.positions * sim.masses[:, np.newaxis], axis=0) / total_mass
        
        # Calculate momentum
        total_momentum = np.sum(sim.masses[:, np.newaxis] * sim.velocities, axis=0)
        momentum_mag = np.linalg.norm(total_momentum)
        
        info = f"""╔{'═'*28}╗
║   SYSTEM INFORMATION   ║
╚{'═'*28}╝

MASSES:
  Body 1: {sim.masses[0]:>6.2f}
  Body 2: {sim.masses[1]:>6.2f}
  Body 3: {sim.masses[2]:>6.2f}
  Total:  {total_mass:>6.2f}

ENERGY:
  Kinetic:   {ke:>8.3f}
  Potential: {pe:>8.3f}
  Total:     {total_energy:>8.3f}

MOMENTUM:
  |p|: {momentum_mag:>12.4f}

CENTER OF MASS:
  X: {com[0]:>10.3f}
  Y: {com[1]:>10.3f}

PARAMETERS:
  G:         {sim.G:>8.3f}
  dt:        {sim.dt:>8.4f}
  Trail:     {sim.trail_length:>8d}

PRESET: {current_preset[0].upper()}
STATUS: {'PAUSED' if paused[0] else 'RUNNING'}
        """
        info_text.set_text(info)
        
        # Update legend with current masses
        legend_elements = [plt.Line2D([0], [0], marker='o', color='w', 
                                      markerfacecolor=sim.colors[i], markersize=10,
                                      label=f'Body {i+1} (m={sim.masses[i]:.1f})', 
                                      linestyle='None') for i in range(3)]
        legend = ax.legend(handles=legend_elements, loc='upper left', 
                          framealpha=0.8, fancybox=True, shadow=True)
        legend.get_frame().set_facecolor('#2a2a2a')
    
    def update_masses(val):
        for i, slider in enumerate(mass_sliders):
            sim.masses[i] = slider.val
    
    def update_dt(val):
        sim.dt = dt_slider.val
    
    def update_trail(val):
        sim.trail_length = int(trail_slider.val)
    
    def update_g(val):
        sim.G = g_slider.val
    
    def toggle_autoscale(label):
        sim.auto_scale = not sim.auto_scale
    
    def clear_trails(event):
        sim.history = [[] for _ in range(3)]
    
    def reset_figure8(event):
        sim.reset('figure-8')
        current_preset[0] = 'figure-8'
        update_slider_values()
    
    def reset_triangle(event):
        sim.reset('triangle')
        current_preset[0] = 'triangle'
        update_slider_values()
    
    def reset_binary(event):
        sim.reset('binary')
        current_preset[0] = 'binary'
        update_slider_values()
    
    def reset_random(event):
        sim.reset('random')
        current_preset[0] = 'random'
        update_slider_values()
    
    def reset_current(event):
        sim.reset(current_preset[0])
        update_slider_values()
    
    def toggle_pause(event):
        paused[0] = not paused[0]
        btn_pause.label.set_text('PLAY' if paused[0] else 'PAUSE')
        btn_pause.ax.set_facecolor('#4ECDC4' if paused[0] else '#FF6B6B')
    
    def update_slider_values():
        for i, slider in enumerate(mass_sliders):
            slider.set_val(sim.masses[i])
    
    # Connect sliders and buttons
    for slider in mass_sliders:
        slider.on_changed(update_masses)
    dt_slider.on_changed(update_dt)
    trail_slider.on_changed(update_trail)
    g_slider.on_changed(update_g)
    
    buttons['Figure-8'].on_clicked(reset_figure8)
    buttons['Triangle'].on_clicked(reset_triangle)
    buttons['Binary'].on_clicked(reset_binary)
    buttons['Random'].on_clicked(reset_random)
    btn_reset.on_clicked(reset_current)
    btn_pause.on_clicked(toggle_pause)
    btn_clear.on_clicked(clear_trails)
    check.on_clicked(toggle_autoscale)
    
    # Animation function
    def animate(frame):
        if not paused[0]:
            # Perform simulation steps (multiple steps per frame for smoother animation)
            for _ in range(3):
                sim.step()
        
        # Update view bounds if auto-scale is enabled
        if sim.auto_scale:
            x_min, x_max, y_min, y_max = sim.get_view_bounds()
            ax.set_xlim(x_min, x_max)
            ax.set_ylim(y_min, y_max)
        
        # Update bodies
        for i in range(3):
            bodies[i].set_data([sim.positions[i, 0]], [sim.positions[i, 1]])
            
            # Update body labels
            body_labels[i].set_position((sim.positions[i, 0], sim.positions[i, 1]))
            
            # Update trails
            if len(sim.history[i]) > 1:
                trail_data = np.array(sim.history[i])
                trails[i].set_data(trail_data[:, 0], trail_data[:, 1])
        
        # Update info every 10 frames to reduce overhead
        if frame % 10 == 0:
            update_info()
        
        return bodies + trails + body_labels
    
    # Initialize
    sim.reset('figure-8')
    update_info()
    
    # Create animation
    anim = FuncAnimation(fig, animate, interval=20, blit=True, cache_frame_data=False)
    
    plt.show()

if __name__ == '__main__':
    main()