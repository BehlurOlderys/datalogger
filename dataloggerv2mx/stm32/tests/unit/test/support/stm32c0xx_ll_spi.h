#ifndef STM32C0XX_LL_SPI_H
#define STM32C0XX_LL_SPI_H

#include <stdint.h>

/* Dummy peripheral struct and instance */
typedef struct {
    volatile uint32_t CR1;
    volatile uint32_t CR2;
    volatile uint32_t SR;
    volatile uint32_t DR;
    volatile uint32_t CRCPR;
    volatile uint32_t RXCRCR;
    volatile uint32_t TXCRCR;
} SPI_TypeDef;

extern SPI_TypeDef mock_spi1;
#define SPI1 (&mock_spi1)

/* Function prototypes for CMock */
uint32_t LL_SPI_IsActiveFlag_TXE(SPI_TypeDef *SPIx);
uint32_t LL_SPI_IsActiveFlag_RXNE(SPI_TypeDef *SPIx);
uint32_t LL_SPI_IsActiveFlag_BSY(SPI_TypeDef *SPIx);
void LL_SPI_TransmitData8(SPI_TypeDef *SPIx, uint8_t TxData);
uint8_t LL_SPI_ReceiveData8(SPI_TypeDef *SPIx);

#endif /* STM32C0XX_LL_SPI_H */
