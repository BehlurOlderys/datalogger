# Software Requirements Specification (SRS)

| Requirement ID | Level | Requirement Statement | Method |
| :--- | :--- | :--- | :--- |
| `REQ-SRS-001` | SRS | Upon reset, the OBC software shall initialize onboard sensors and transmit "MODE=IDLE" via UART within 100 ms. | `TEST` |
| `REQ-SRS-002` | SRS | (to be renumbered!)When the flash page buffer reaches its maximum capacity, the OBC software shall overwrite the oldest buffered entries in a circular manner without exceeding allocated buffer boundaries. | `TEST` |
