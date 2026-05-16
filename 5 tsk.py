import tkinter as tk
import random
import math
from typing import List


class Molecule:
    """Class representing a molecule with physical properties.
    
    Attributes:
        __x (float): X-coordinate of molecule center.
        __y (float): Y-coordinate of molecule center.
        __size (float): Molecule radius in pixels.
        __speed_x (float): Horizontal velocity component.
        __speed_y (float): Vertical velocity component.
        __color (str): Fill color of the molecule.
        __canvas (tk.Canvas): Reference to the drawing canvas.
        __id (int): Canvas object identifier.
    """
    
    def __init__(self, canvas: tk.Canvas, x: float, y: float, 
                 size: float, speed_x: float, speed_y: float, 
                 color: str) -> None:
        """Initialize a molecule with position, size, speed and color.
        
        Args:
            canvas: Tkinter canvas to draw the molecule on.
            x: Initial X coordinate of molecule center.
            y: Initial Y coordinate of molecule center.
            size: Molecule radius in pixels.
            speed_x: Initial horizontal velocity.
            speed_y: Initial vertical velocity.
            color: Fill color for the molecule.
        """
        self.__x: float = x
        self.__y: float = y
        self.__size: float = size
        self.__speed_x: float = speed_x
        self.__speed_y: float = speed_y
        self.__color: str = color
        self.__canvas: tk.Canvas = canvas
        self.__id: int = canvas.create_oval(
            x - size, y - size, 
            x + size, y + size,
            fill=color, outline='black'
        )
    
    def get_x(self) -> float:
        """Get the X coordinate of molecule center.
        
        Returns:
            Current X coordinate as float.
        """
        return self.__x
    
    def get_y(self) -> float:
        """Get the Y coordinate of molecule center.
        
        Returns:
            Current Y coordinate as float.
        """
        return self.__y
    
    def get_size(self) -> float:
        """Get the molecule radius.
        
        Returns:
            Molecule radius in pixels.
        """
        return self.__size
    
    def get_speed_x(self) -> float:
        """Get the horizontal velocity.
        
        Returns:
            Horizontal velocity component.
        """
        return self.__speed_x
    
    def get_speed_y(self) -> float:
        """Get the vertical velocity.
        
        Returns:
            Vertical velocity component.
        """
        return self.__speed_y
    
    def set_speed_x(self, speed_x: float) -> None:
        """Set the horizontal velocity.
        
        Args:
            speed_x: New horizontal velocity value.
        """
        self.__speed_x = speed_x
    
    def set_speed_y(self, speed_y: float) -> None:
        """Set the vertical velocity.
        
        Args:
            speed_y: New vertical velocity value.
        """
        self.__speed_y = speed_y
    
    def set_position(self, x: float, y: float) -> None:
        """Set the molecule position directly.
        
        Args:
            x: New X coordinate.
            y: New Y coordinate.
        """
        self.__x = x
        self.__y = y
    
    def move(self, width: int, height: int) -> None:
        """Move molecule and handle wall collisions.
        
        Updates position based on current velocity and bounces off
        canvas boundaries with velocity inversion.
        
        Args:
            width: Canvas width in pixels.
            height: Canvas height in pixels.
        """
        self.__x += self.__speed_x
        self.__y += self.__speed_y
        
        if self.__x - self.__size <= 0 or self.__x + self.__size >= width:
            self.__speed_x = -self.__speed_x
        
        if self.__y - self.__size <= 0 or self.__y + self.__size >= height:
            self.__speed_y = -self.__speed_y
        
        self.__canvas.coords(
            self.__id,
            self.__x - self.__size, self.__y - self.__size,
            self.__x + self.__size, self.__y + self.__size
        )
    
    def collides_with(self, other: 'Molecule') -> bool:
        """Check if this molecule collides with another molecule.
        
        Calculates Euclidean distance between centers and compares
        with sum of radii.
        
        Args:
            other: Another Molecule object to check collision with.
        
        Returns:
            True if molecules are touching or overlapping, False otherwise.
        """
        dx: float = self.__x - other.get_x()
        dy: float = self.__y - other.get_y()
        distance: float = math.sqrt(dx**2 + dy**2)
        return distance < (self.__size + other.get_size())
    
    def bounce_off(self, other: 'Molecule') -> None:
        """Perform elastic bounce between two colliding molecules.
        
        Swaps velocities (simplified elastic collision) and separates
        overlapping molecules to prevent sticking.
        
        Args:
            other: Another Molecule object to bounce off.
        """
        self.__speed_x, other.__speed_x = other.__speed_x, self.__speed_x
        self.__speed_y, other.__speed_y = other.__speed_y, self.__speed_y
        
        dx: float = self.__x - other.get_x()
        dy: float = self.__y - other.get_y()
        distance: float = math.sqrt(dx**2 + dy**2)
        
        if distance == 0:
            return
        
        overlap: float = self.__size + other.get_size() - distance
        if overlap > 0:
            angle: float = math.atan2(dy, dx)
            self.__x += math.cos(angle) * overlap / 2
            self.__y += math.sin(angle) * overlap / 2
            other.set_position(
                other.get_x() - math.cos(angle) * overlap / 2,
                other.get_y() - math.sin(angle) * overlap / 2
            )


class BrownianMotion:
    """Main simulation class managing the Brownian motion application.
    
    Attributes:
        width (int): Canvas width in pixels.
        height (int): Canvas height in pixels.
        molecules (List[Molecule]): List of all molecules in simulation.
        running (bool): Simulation state (True = moving, False = paused).
        root (tk.Tk): Main application window.
        canvas (tk.Canvas): Drawing canvas.
        info (tk.Label): Label displaying molecule count.
    """
    
    def __init__(self) -> None:
        """Initialize the simulation window, controls and molecules."""
        self.width: int = 800
        self.height: int = 600
        self.molecules: List[Molecule] = []
        self.running: bool = True
        
        self.root: tk.Tk = tk.Tk()
        self.root.title("Brownian Motion - Molecular Simulation")
        
        self.canvas: tk.Canvas = tk.Canvas(
            self.root, width=self.width, 
            height=self.height, bg='lightblue'
        )
        self.canvas.pack()
        
        btn_frame: tk.Frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        tk.Button(
            btn_frame, text='Start', command=self.start,
            bg='green', fg='white', padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame, text='Pause', command=self.pause,
            bg='orange', fg='white', padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame, text='Reset', command=self.reset,
            bg='blue', fg='white', padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame, text='Add', command=self.add_molecule,
            bg='purple', fg='white', padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame, text='Remove', command=self.remove_molecule,
            bg='red', fg='white', padx=10
        ).pack(side=tk.LEFT, padx=5)
        
        # Information label
        self.info: tk.Label = tk.Label(
            self.root, text='Molecules: 0', font=('Arial', 10)
        )
        self.info.pack(pady=5)
        
        self.create_molecules(20)
        
        self.animate()
        
        self.root.mainloop()
    
    def create_molecules(self, count: int) -> None:
        """Create specified number of random non-overlapping molecules.
        
        Generates molecules with random sizes, positions, speeds and colors.
        Ensures new molecules don't overlap with existing ones.
        
        Args:
            count: Number of molecules to create.
        """
        self.molecules.clear()
        self.canvas.delete('all')
        
        colors: List[str] = [
            'red', 'blue', 'green', 'orange', 'purple', 'brown', 
            'pink', 'cyan', 'magenta', 'yellow'
        ]
        
        for _ in range(count):
            size: float = random.choice([8, 12, 16, 20])
            
            x: float = random.uniform(size + 10, self.width - size - 10)
            y: float = random.uniform(size + 10, self.height - size - 10)
            
            # Random velocities
            speed_x: float = random.uniform(-2, 2)
            speed_y: float = random.uniform(-2, 2)
            
            color: str = random.choice(colors)
            
            overlap: bool = False
            for m in self.molecules:
                dx: float = x - m.get_x()
                dy: float = y - m.get_y()
                if math.sqrt(dx**2 + dy**2) < (size + m.get_size() + 10):
                    overlap = True
                    break
            
            if not overlap:
                mol: Molecule = Molecule(
                    self.canvas, x, y, size, speed_x, speed_y, color
                )
                self.molecules.append(mol)
        
        self.info.config(text=f'Molecules: {len(self.molecules)}')
    
    def add_molecule(self) -> None:
        """Add one new random molecule to the simulation.
        
        Attempts to find a non-overlapping position for the new molecule.
        """
        colors: List[str] = [
            'red', 'blue', 'green', 'orange', 'purple', 'brown', 
            'pink', 'cyan', 'magenta', 'yellow'
        ]
        
        size: float = random.choice([8, 12, 16, 20])
        
        for _ in range(100):
            x: float = random.uniform(size + 10, self.width - size - 10)
            y: float = random.uniform(size + 10, self.height - size - 10)
            
            overlap: bool = False
            for m in self.molecules:
                dx: float = x - m.get_x()
                dy: float = y - m.get_y()
                if math.sqrt(dx**2 + dy**2) < (size + m.get_size() + 10):
                    overlap = True
                    break
            
            if not overlap:
                speed_x: float = random.uniform(-2, 2)
                speed_y: float = random.uniform(-2, 2)
                color: str = random.choice(colors)
                mol: Molecule = Molecule(
                    self.canvas, x, y, size, speed_x, speed_y, color
                )
                self.molecules.append(mol)
                self.info.config(text=f'Molecules: {len(self.molecules)}')
                break
    
    def remove_molecule(self) -> None:
        """Remove the last molecule from the simulation.
        
        Keeps at least one molecule in the simulation.
        """
        if len(self.molecules) > 1:
            removed: Molecule = self.molecules.pop()
            self.canvas.delete(removed._Molecule__id)
            self.info.config(text=f'Molecules: {len(self.molecules)}')
    
    def start(self) -> None:
        """Start or resume the simulation movement."""
        self.running = True
    
    def pause(self) -> None:
        """Pause the simulation movement."""
        self.running = False
    
    def reset(self) -> None:
        """Reset the simulation to initial state.
        
        Stops movement, clears all molecules and creates 20 new ones.
        """
        self.running = False
        self.create_molecules(20)
        self.running = True
    
    def handle_collisions(self) -> None:
        """Detect and resolve all collisions between molecules.
        
        Iterates through all pairs of molecules and applies bounce
        physics if they are colliding.
        """
        n: int = len(self.molecules)
        for i in range(n):
            for j in range(i + 1, n):
                if self.molecules[i].collides_with(self.molecules[j]):
                    self.molecules[i].bounce_off(self.molecules[j])
    
    def animate(self) -> None:
        """Main animation loop.
        
        Updates molecule positions, handles collisions and schedules
        the next frame. Runs at approximately 50 FPS.
        """
        if self.running:
            for mol in self.molecules:
                mol.move(self.width, self.height)
            
            self.handle_collisions()
    
        self.root.after(20, self.animate)


if __name__ == '__main__':
    print("=" * 50)
    print("BROWNIAN MOTION SIMULATION")
    print("=" * 50)
    print("Molecules of different sizes move chaotically")
    print("and bounce off each other and walls.")
    print("\nControls:")
    print("  Start - resume movement")
    print("  Pause - stop movement")
    print("  Reset - restart simulation")
    print("  Add - add new molecule")
    print("  Remove - remove last molecule")
    print("=" * 50)
    
    BrownianMotion()