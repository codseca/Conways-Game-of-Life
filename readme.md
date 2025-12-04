# Game of Life Project


This project is a combined Python (Pygame) and emu8086 Assembly implementation of Conway’s Game of Life.  
Python handles rendering + UI.  
Assembly handles low-level neighbor-counting optimization.

## Controls
- **Left Click** → Activate cell  
- **Right Click** → Erase cell  
- **SPACE** → Start / Pause  
- **S** → Step once  
- **C** → Clear grid  

## Files Included
- `main.py` → Full game engine  
- `life.asm` → Neighbor counter (8086)  
- `assembly_bridge.py` → Connect Python to ASM  
- `config.py` → Global settings  
- `utils.py` → Drawing + Python neighbor logic  
