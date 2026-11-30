/*
 * logger.c
 *
 *  Created on: Oct 26, 2026
 *      Author: florian
 */
#include "logger.h"
#include "base.h"

static void sendOneChar(char c)
{
    while (!LL_USART_IsActiveFlag_TXE(USART1));
    LL_USART_TransmitData8(USART1, c);
}

void sendStringUart(char *str) {
    while (*str) {
        sendOneChar(*str++);
    }
}

void sendBytesUart(const void *data, uint16_t len) {
    const uint8_t *p = (const uint8_t *)data;
    while (len--) {
        while (!LL_USART_IsActiveFlag_TXE(USART1)) {}
        LL_USART_TransmitData8(USART1, *p++);
    }
}

void sendBytesUartHex(const void *data, uint16_t len) {
    const uint8_t *p = (const uint8_t *)data;
    static const uint8_t maxSymbolsInLine = 16;
    uint8_t lineCounter = 0;
    while (len--) {
        char hex[3] = {0, 0, 0x20};
        byteToHex(*p++, hex);
        for (uint8_t i=0; i<3; ++i)
        {
            sendOneChar(hex[i]);
        }
        if (++lineCounter >= maxSymbolsInLine)
        {
            lineCounter = 0;
            sendOneChar('\r');
            sendOneChar('\n');
        }
    }
}
