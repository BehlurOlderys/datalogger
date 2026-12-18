/*
 * page_buffer.c
 *
 *  Created on: Dec 8, 2026
 *      Author: florian
 */
#include "page_buffer.h"
#include <stdint.h>

static volatile uint8_t pagesWriteIndex = 0;
static volatile uint8_t pagesReadIndex = 0;

static FlashPage_t buffer[PAGE_BUFFER_SIZE] = {0};

ErrorStatus getFlashPage(FlashPage_t** dest)
{
    *dest = &buffer[pagesWriteIndex];  // TODO: for now...
    pagesWriteIndex++;
    if (pagesWriteIndex >= PAGE_BUFFER_SIZE)
    {
        pagesWriteIndex = 0;
    }
    return SUCCESS;
}
