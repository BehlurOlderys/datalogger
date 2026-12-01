#include "base.h"
#include "stm32c0xx.h"

void uintToAscii(uint64_t val, char* buf, uint8_t size){
    for (; size>0; --size){
        buf[size-1] = (val % 10) + '0';
        val /= 10;
    }
}
void intToAscii(int16_t val, char* buf, uint8_t size) {
    uint32_t uval;
    if (val < 0) {
        buf[0] = '-';
        uval = (uint32_t)(-val);
    } else {
        buf[0] = '+';
        uval = (uint32_t)val;
    }
    for (; size > 1; --size) {
        buf[size - 1] = (uval % 10) + '0';
        uval /= 10;
    }
}

void byteToHex(uint8_t byte, char out[3]) {
    const static char hex[] = "0123456789ABCDEF";
    out[0] = hex[byte >> 4];
    out[1] = hex[byte & 0x0F];
}

void addressToHex(uint32_t address, char str[11])
{
    const static char head[5] = {"0x00"};
    for (uint8_t i = 0; i<4; ++i){ str[i] = head[i]; }
    byteToHex((uint8_t)((address >> 16) & 0xFF), (char*)(&str[4]));
    byteToHex((uint8_t)((address >> 8)  & 0xFF), (char*)(&str[6]));
    byteToHex((uint8_t)((address)       & 0xFF), (char*)(&str[8]));
}

void delay1ms(void) {
    SysTick->LOAD = 12000 - 1;
    SysTick->VAL = 0;
    SysTick->CTRL = SysTick_CTRL_CLKSOURCE_Msk | SysTick_CTRL_ENABLE_Msk;
    while (!(SysTick->CTRL & SysTick_CTRL_COUNTFLAG_Msk));
    SysTick->CTRL = 0;
}
