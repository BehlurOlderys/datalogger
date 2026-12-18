/*
 * mx25l32.c
 *
 *  Created on: Nov 22, 2026
 *      Author: florian
 */

#include "mx25l32.h"

#include "mh_spi.h"
#include "stm32c0xx_ll_gpio.h"
#include "stm32c0xx_ll_spi.h"

#define FLASH_CS_Pin LL_GPIO_PIN_0
#define FLASH_CS_GPIO_Port GPIOA

#define MX25L32_REG_JEDEC_ID 0x9F
#define MX25L32_REG_PP       0x02
#define MX25L32_REG_READOUT  0x03
#define MX25L32_REG_WREN     0x06

#define MX25L32_VAL_EXPECTED_ID1 0xC2
#define MX25L32_VAL_EXPECTED_ID2 0x20
#define MX25L32_VAL_EXPECTED_ID3 0x16

#define MX25L32_VAL_SPI_DUMMY 0xFF

ErrorStatus mx25l32Init()
{
    volatile char recvOut[4] = {0};

    LL_GPIO_ResetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);
    readAndWrite1bSPI(MX25L32_REG_JEDEC_ID); // JEDEC ID
    recvOut[0] = readAndWrite1bSPI(MX25L32_VAL_SPI_DUMMY);
    recvOut[1] = readAndWrite1bSPI(MX25L32_VAL_SPI_DUMMY);
    recvOut[2] = readAndWrite1bSPI(MX25L32_VAL_SPI_DUMMY);
    while (LL_SPI_IsActiveFlag_BSY(SPI1));
    LL_GPIO_SetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);

    const uint8_t status = // For MX25L32
        (recvOut[0] != MX25L32_VAL_EXPECTED_ID1) ||
        (recvOut[1] != MX25L32_VAL_EXPECTED_ID2) ||
        (recvOut[2] != MX25L32_VAL_EXPECTED_ID3);

    return status ? ERROR : SUCCESS;
}

ErrorStatus mx25l32ReadBytes(uint32_t address, uint64_t size, uint8_t* where)
{
    const uint8_t addressH = (address >> 16) & 0xFF;
    const uint8_t addressM = (address >> 8)  & 0xFF;
    const uint8_t addressL =  address        & 0xFF;
    LL_GPIO_ResetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);
    readAndWrite1bSPI(MX25L32_REG_READOUT); // JEDEC ID
    readAndWrite1bSPI(addressH);
    readAndWrite1bSPI(addressM);
    readAndWrite1bSPI(addressL);

    for (uint64_t i=0; i<size; ++i)
    {
        where[i] = readAndWrite1bSPI(MX25L32_VAL_SPI_DUMMY);
    }

    while (LL_SPI_IsActiveFlag_BSY(SPI1));
    LL_GPIO_SetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);

    return SUCCESS;
}

ErrorStatus mx25l32Write256(uint32_t address, uint8_t const* data)
{
    const uint8_t addressH = (address >> 16) & 0xFF;
    const uint8_t addressM = (address >> 8)  & 0xFF;
    const uint8_t addressL =  address        & 0xFF;

    LL_GPIO_ResetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);
    readAndWrite1bSPI(MX25L32_REG_WREN);
    while (LL_SPI_IsActiveFlag_BSY(SPI1));
    LL_GPIO_SetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);

    __NOP(); __NOP(); __NOP(); __NOP(); // TODO: should be just enough, but it could fail on some fast uC

    LL_GPIO_ResetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);
    readAndWrite1bSPI(MX25L32_REG_PP);

    readAndWrite1bSPI(addressH);
    readAndWrite1bSPI(addressM);
    readAndWrite1bSPI(addressL);

    for (uint16_t i=0; i < 256; ++i)
    {
        readAndWrite1bSPI(data[i]);
    }

    while (LL_SPI_IsActiveFlag_BSY(SPI1));
    LL_GPIO_SetOutputPin(FLASH_CS_GPIO_Port, FLASH_CS_Pin);
    return SUCCESS;
}


ErrorStatus mx25l32Erase4kB(uint32_t address)
{
    // TODO: probably very easy but not now
    return SUCCESS;
}
