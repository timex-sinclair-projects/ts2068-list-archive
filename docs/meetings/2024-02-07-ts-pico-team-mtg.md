# TS Pico Team Mtg — February 7, 2024

*Jeff Burrell, Ricardo Calcagno, Tim Swenson, Gustavo*

Jeff Burrell led a hands-on VHDL tutorial using Altera/Intel Quartus 13 and ModelSim, walking the group through his workflow for FPGA design. He picked a 74138 3-to-8 decoder as the worked example and demonstrated the full flow from creating a new Quartus project, through writing the VHDL source, to compiling and simulating it. Jeff emphasized why he stays in Quartus even when targeting other FPGAs (he trusts the toolchain and finds the Efinix/Affinity tools crude by comparison).

The VHDL walk-through covered the structural anatomy of a source file — libraries, the entity defining IO pins (including bidirectional in-out), and one or more architectures describing behavior. Jeff illustrated signals vs. variables (delta-time updates in simulation), constants, standard_logic_vector types, arrays/register files, and abstract types used for state machines. He showed two ways to describe the 74138's logic — a `with...select` statement and a `when` statement — and demonstrated concatenating the enable and select inputs into a single vector. Questions from Ricardo clarified that underscores in numeric literals are purely for readability, that radix choice (binary/octal/hex) doesn't affect synthesis, and that device selection isn't required just to compile and simulate.

For the simulation half, Jeff built a test bench: an entity with no ports, the DUT declared as a component, a generated 1 MHz clock (invert after 500 ns), a reset that goes high after 1 µs, and a 6-bit counter driving the 138's select and enable lines so the active-low output should sweep through. He noted ModelSim won't tolerate counters that just roll over — you must explicitly wrap them — and that VHDL's strong typing forces you to cast a standard_logic_vector to unsigned to increment it and back again. He then compiled the project in ModelSim (sometimes needing two passes to resolve dependencies), loaded the test bench, dragged signals into the waveform viewer, ran 200 µs of simulation, and showed the expected one-cold output pattern walking through the bits when both active-low enables were low.

The group discussed the gap between simulation and synthesis: constructs that simulate cleanly but won't synthesize (e.g. a signal driven from two places becomes a short circuit in hardware), and the distinction between concurrent statements (random logic) and sequential ones inside a `process` (clocked logic). Tim shared the frustration of code that simulates fine but fails to synthesize, and recommended NANDLand's Verilog/VHDL video tutorials. Jeff closed by pointing out that writing good self-checking test benches is its own discipline — as much work as the design itself — and that he has a textbook covering the topic in depth.

## Highlights

- Jeff Burrell gave a live VHDL tutorial in Quartus 13, building a 74138 decoder as the worked example.
- Covered VHDL anatomy: libraries, entity/architecture, signals vs. variables, types, and two ways (`with...select` and `when`) to describe the same logic.
- Built a test bench with a 1 MHz clock, 1 µs reset, and a 6-bit counter driving the 138's inputs, then ran it for 200 µs in ModelSim.
- Discussed the simulation-vs-synthesis gap (e.g. multi-driven signals shorting in hardware) and concurrent vs. sequential (process-based) constructs.
- Tim recommended NANDLand's Verilog/VHDL video tutorials as a learning resource.

---

**Projects discussed:** [FPGA "Advanced 2068"](../projects/fpga-2068.md)
**Topics:** [Hardware projects & new boards](../topics/hardware-projects.md) · [Prototypes & rarities](../topics/prototypes.md) · [TS2068 / TC2068](../topics/ts2068.md) · [User group meetings & events](../topics/meetings.md)

> Summary generated from the meeting recording; the full transcript is kept in the group's private archive.