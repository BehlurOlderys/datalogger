/*
 * mx25l32.h
 *
 *  Created on: Nov 22, 2026
 *      Author: florian
 */

#ifndef INC_MX25L32_H_
#define INC_MX25L32_H_

#include <stdint.h>
#include "stm32c0xx.h"

#define MX25L32_MAX_PAGES    INT64_C(16384) // 2^14 = 16384

ErrorStatus mx25l32Init();
ErrorStatus mx25l32Write256(uint32_t address, uint8_t const* data);
ErrorStatus mx25l32ReadBytes(uint32_t address, uint64_t size, uint8_t* where);
ErrorStatus mx25l32Erase4kB(uint32_t address);

#endif /* INC_MX25L32_H_ */
