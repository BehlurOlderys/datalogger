#ifndef STM32C0XX_LL_I2C_H
#define STM32C0XX_LL_I2C_H

#include <stdint.h>

/* Dummy peripheral struct and instance */
typedef struct {
    volatile uint32_t CR1;
    volatile uint32_t CR2;
    volatile uint32_t ISR;
    volatile uint32_t ICR;
    volatile uint32_t RXDR;
    volatile uint32_t TXDR;
} I2C_TypeDef;

extern I2C_TypeDef mock_i2c1;
#define USART1 (&mock_usart1)

static I2C_TypeDef dummy_i2c1;
#define I2C1 (&dummy_i2c1)

/* LL I2C Constants */
#define LL_I2C_ADDRSLAVE_7BIT          0x00000000U
#define LL_I2C_MODE_SOFTEND            0x00000000U
#define LL_I2C_MODE_AUTOEND            0x02000000U
#define LL_I2C_GENERATE_START_WRITE    0x00002000U
#define LL_I2C_GENERATE_START_READ     0x00002400U

uint32_t LL_I2C_IsActiveFlag_BUSY(I2C_TypeDef *I2Cx);
uint32_t LL_I2C_IsActiveFlag_TXIS(I2C_TypeDef *I2Cx);
uint32_t LL_I2C_IsActiveFlag_TC(I2C_TypeDef *I2Cx);
uint32_t LL_I2C_IsActiveFlag_RXNE(I2C_TypeDef *I2Cx);
uint32_t LL_I2C_IsActiveFlag_STOP(I2C_TypeDef *I2Cx);
void LL_I2C_HandleTransfer(I2C_TypeDef *I2Cx, uint32_t SlaveAddr, uint32_t SlaveAddrSize,
                                         uint32_t TransferSize, uint32_t EndMode, uint32_t Request);
void LL_I2C_TransmitData8(I2C_TypeDef *I2Cx, uint8_t Data);
uint8_t LL_I2C_ReceiveData8(I2C_TypeDef *I2Cx);
void LL_I2C_ClearFlag_STOP(I2C_TypeDef *I2Cx);

#endif  // STM32C0XX_LL_I2C_H
