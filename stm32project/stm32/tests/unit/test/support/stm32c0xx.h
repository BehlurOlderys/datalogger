#ifndef STM32C0XX_H
#define STM32C0XX_H

#include <stdint.h>

typedef enum {
    ERROR = 0U,
    SUCCESS = !ERROR
} ErrorStatus;

#define SysTick_CTRL_CLKSOURCE_Pos   2U
#define SysTick_CTRL_CLKSOURCE_Msk   (1UL << SysTick_CTRL_CLKSOURCE_Pos)

#ifndef __NOP
#define __NOP() do { } while (0)
#endif

#endif  // STM32C0XX_H
