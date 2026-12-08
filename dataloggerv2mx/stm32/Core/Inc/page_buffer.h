/*
 * page_buffer.h
 *
 *  Created on: Dec 8, 2026
 *      Author: florian
 */

#ifndef INC_PAGE_BUFFER_H_
#define INC_PAGE_BUFFER_H_

#include "stm32c0xx.h"
#include "data_structures.h"

#define PAGE_BUFFER_SIZE 6

ErrorStatus getFlashPage(FlashPage_t** dest);

#endif /* INC_PAGE_BUFFER_H_ */
