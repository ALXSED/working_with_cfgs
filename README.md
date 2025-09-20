# Bril CFG Analysis Tool

This project is a simple Python tool for analyzing **Bril programs** in JSON format.  
It can split instructions into **basic blocks**, build the **Control Flow Graph (CFG)**, compute **shortest paths**, **reverse postorder**, find **back edges**, and check if the CFG is **reducible**.

---

## Files

- `json_cfg.py` – main program, reads Bril JSON and prints results  
- `cfg_utils.py` – helper functions that analyze the CFG  
- `NAME_test.json` – example/test Bril json programs  

---

## How the code works

### json_cfg.py

1. Reads a Bril JSON file that contains functions and instructions.  
2. Splits instructions into **basic blocks** using `form_blocks`:  
   - A **new block** starts at a label.  
   - A block ends when there is a `jmp`, `br`, or `ret` instruction.  
3. Builds a **CFG** using `get_cfg`:  
   - Maps each block to its successor blocks (where execution can go next).  
4. Finds the **entry block** (the first block in the function).  
5. Calls functions from `cfg_utils.py` to analyze the CFG:  
   - Compute **path lengths** from the entry block  
   - Compute **reverse postorder**  
   - Find **back edges**  
   - Check if the CFG is **reducible**  
6. Prints all results clearly.

---

### cfg_utils.py

#### get_path_lengths(cfg, entry)

- Uses a **queue** to explore blocks starting from the entry.  
- Tracks the number of steps (edges) to reach each block.  
- Each block is only added the first time it is reached to ensure the **shortest path**.  
- Returns a dictionary `{block: distance_from_entry}`.

#### reverse_postorder(cfg, entry)

- Uses **Depth-First Search (DFS)** starting from the entry block.  
- Visits **all successors before the current block**.  
- After DFS, reverses the order to produce **reverse postorder**.  
- Useful for analyses that need children to be visited before parents.

#### find_back_edges(cfg, entry)

- Uses DFS and a **stack** to track the current path of visited blocks.  
- If it finds an edge to a block already in the stack, it is a **back edge**.  
- Back edges usually indicate **loops** in the CFG.  

#### is_reducible(cfg, entry)

- Uses **Tarjan’s algorithm** to find **strongly connected components (SCCs)**, which are groups of blocks that form cycles.  
- Counts how many edges from **outside the SCC enter the SCC**.  
- If any SCC has **more than one entry**, the CFG is **irreducible**.  
- Otherwise, it is **reducible**.  

---

## How to use

1. Make sure **Python 3** is installed.  
2. Put your Bril JSON file in the same folder (`example.json`).  
3. Run the program with main being json_cfg.py in your CLI
    - Example usage "python json_cfg.py `example.json`

