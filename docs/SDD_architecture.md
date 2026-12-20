General architecture description

Module works as simple FSM in infinite while loop.
Sensors generate interrupts when measurements are ready, and these interrupts schedule tasks to read mesurements.
Measurements are stored in external FLASH memory.
FSM states can be changed by UART commands, inside state execution functions and errors happening in any place in code.
Memory is structurized so that writing and readout are efficient in terms of device weariness.

