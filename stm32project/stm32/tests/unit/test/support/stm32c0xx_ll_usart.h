#ifndef STM32C0XX_LL_USART_H
#define STM32C0XX_LL_USART_H

#include <stdint.h>

// Dummy peripheral type and instance so USART1 compiles on x86
typedef struct {
    volatile uint32_t ISR;
    volatile uint32_t TDR;
} USART_TypeDef;

extern USART_TypeDef mock_usart1;
#define USART1 (&mock_usart1)

// Function prototypes (CMock can automatically generate mocks from these!)
uint32_t LL_USART_IsActiveFlag_TXE(USART_TypeDef *USARTx);
void LL_USART_TransmitData8(USART_TypeDef *USARTx, uint8_t Value);

#endif  // STM32C0XX_LL_USART_H
