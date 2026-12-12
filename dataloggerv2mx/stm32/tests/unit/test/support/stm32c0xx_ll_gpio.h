#ifndef STM32C0XX_LL_GPIO_H
#define STM32C0XX_LL_GPIO_H

#include <stdint.h>

typedef struct {
    volatile uint32_t MODER;
    volatile uint32_t OTYPER;
    volatile uint32_t OSPEEDR;
    volatile uint32_t PUPDR;
    volatile uint32_t IDR;
    volatile uint32_t ODR;
    volatile uint32_t BSRR;
    volatile uint32_t LCKR;
    volatile uint32_t AFR[2];
    volatile uint32_t BRR;
} GPIO_TypeDef;

extern GPIO_TypeDef mock_gpioa;
extern GPIO_TypeDef mock_gpiob;
extern GPIO_TypeDef mock_gpioc;
extern GPIO_TypeDef mock_gpiod;
extern GPIO_TypeDef mock_gpiof;

#define GPIOA (&mock_gpioa)
#define GPIOB (&mock_gpiob)
#define GPIOC (&mock_gpioc)
#define GPIOD (&mock_gpiod)
#define GPIOF (&mock_gpiof)

#define LL_GPIO_PIN_0   (1U << 0)
#define LL_GPIO_PIN_1   (1U << 1)
#define LL_GPIO_PIN_2   (1U << 2)
#define LL_GPIO_PIN_3   (1U << 3)
#define LL_GPIO_PIN_4   (1U << 4)
#define LL_GPIO_PIN_5   (1U << 5)
#define LL_GPIO_PIN_6   (1U << 6)
#define LL_GPIO_PIN_7   (1U << 7)
#define LL_GPIO_PIN_8   (1U << 8)
#define LL_GPIO_PIN_9   (1U << 9)
#define LL_GPIO_PIN_10  (1U << 10)
#define LL_GPIO_PIN_11  (1U << 11)
#define LL_GPIO_PIN_12  (1U << 12)
#define LL_GPIO_PIN_13  (1U << 13)
#define LL_GPIO_PIN_14  (1U << 14)
#define LL_GPIO_PIN_15  (1U << 15)

/* Function prototypes for CMock */
void LL_GPIO_SetOutputPin(GPIO_TypeDef *GPIOx, uint32_t PinMask);
void LL_GPIO_ResetOutputPin(GPIO_TypeDef *GPIOx, uint32_t PinMask);
void LL_GPIO_TogglePin(GPIO_TypeDef *GPIOx, uint32_t PinMask);
uint32_t LL_GPIO_IsInputPinSet(GPIO_TypeDef *GPIOx, uint32_t PinMask);

#endif /* STM32C0XX_LL_GPIO_H */
