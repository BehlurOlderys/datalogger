################################################################################
# Automatically-generated file. Do not edit!
# Toolchain: GNU Tools for STM32 (14.3.rel1)
################################################################################

# Add inputs and outputs from these tool invocations to the build variables 
C_SRCS += \
../Core/Src/base.c \
../Core/Src/bmp388.c \
../Core/Src/data_structures.c \
../Core/Src/logger.c \
../Core/Src/lsm6dso.c \
../Core/Src/main.c \
../Core/Src/mh_i2c.c \
../Core/Src/mh_spi.c \
../Core/Src/mx25l32.c \
../Core/Src/page_buffer.c \
../Core/Src/stm32c0xx_it.c \
../Core/Src/syscalls.c \
../Core/Src/sysmem.c \
../Core/Src/system_stm32c0xx.c 

OBJS += \
./Core/Src/base.o \
./Core/Src/bmp388.o \
./Core/Src/data_structures.o \
./Core/Src/logger.o \
./Core/Src/lsm6dso.o \
./Core/Src/main.o \
./Core/Src/mh_i2c.o \
./Core/Src/mh_spi.o \
./Core/Src/mx25l32.o \
./Core/Src/page_buffer.o \
./Core/Src/stm32c0xx_it.o \
./Core/Src/syscalls.o \
./Core/Src/sysmem.o \
./Core/Src/system_stm32c0xx.o 

C_DEPS += \
./Core/Src/base.d \
./Core/Src/bmp388.d \
./Core/Src/data_structures.d \
./Core/Src/logger.d \
./Core/Src/lsm6dso.d \
./Core/Src/main.d \
./Core/Src/mh_i2c.d \
./Core/Src/mh_spi.d \
./Core/Src/mx25l32.d \
./Core/Src/page_buffer.d \
./Core/Src/stm32c0xx_it.d \
./Core/Src/syscalls.d \
./Core/Src/sysmem.d \
./Core/Src/system_stm32c0xx.d 


# Each subdirectory must supply rules for building sources it contributes
Core/Src/%.o Core/Src/%.su Core/Src/%.cyclo: ../Core/Src/%.c Core/Src/subdir.mk
	arm-none-eabi-gcc "$<" -mcpu=cortex-m0plus -std=gnu11 -g3 -DDEBUG -DSTM32C031xx -DUSE_FULL_LL_DRIVER -DHSE_VALUE=8000000 -DHSE_STARTUP_TIMEOUT=100 -DLSE_STARTUP_TIMEOUT=5000 -DLSE_VALUE=32768 -DEXTERNAL_CLOCK_VALUE=12288000 -DHSI_VALUE=48000000 -DLSI_VALUE=32000 -DVDD_VALUE=3300 -DPREFETCH_ENABLE=0 -DINSTRUCTION_CACHE_ENABLE=1 -DDATA_CACHE_ENABLE=1 -c -I../Core/Inc -I../Drivers/STM32C0xx_HAL_Driver/Inc -I../Drivers/CMSIS/Device/ST/STM32C0xx/Include -I../Drivers/CMSIS/Include -Os -ffunction-sections -fdata-sections -Wall -Werror -fstack-usage -ftls-model=local-exec -MMD -MP -MF"$(@:%.o=%.d)" -MT"$@" --specs=nano.specs -mfloat-abi=soft -mthumb -o "$@"

clean: clean-Core-2f-Src

clean-Core-2f-Src:
	-$(RM) ./Core/Src/base.cyclo ./Core/Src/base.d ./Core/Src/base.o ./Core/Src/base.su ./Core/Src/bmp388.cyclo ./Core/Src/bmp388.d ./Core/Src/bmp388.o ./Core/Src/bmp388.su ./Core/Src/data_structures.cyclo ./Core/Src/data_structures.d ./Core/Src/data_structures.o ./Core/Src/data_structures.su ./Core/Src/logger.cyclo ./Core/Src/logger.d ./Core/Src/logger.o ./Core/Src/logger.su ./Core/Src/lsm6dso.cyclo ./Core/Src/lsm6dso.d ./Core/Src/lsm6dso.o ./Core/Src/lsm6dso.su ./Core/Src/main.cyclo ./Core/Src/main.d ./Core/Src/main.o ./Core/Src/main.su ./Core/Src/mh_i2c.cyclo ./Core/Src/mh_i2c.d ./Core/Src/mh_i2c.o ./Core/Src/mh_i2c.su ./Core/Src/mh_spi.cyclo ./Core/Src/mh_spi.d ./Core/Src/mh_spi.o ./Core/Src/mh_spi.su ./Core/Src/mx25l32.cyclo ./Core/Src/mx25l32.d ./Core/Src/mx25l32.o ./Core/Src/mx25l32.su ./Core/Src/page_buffer.cyclo ./Core/Src/page_buffer.d ./Core/Src/page_buffer.o ./Core/Src/page_buffer.su ./Core/Src/stm32c0xx_it.cyclo ./Core/Src/stm32c0xx_it.d ./Core/Src/stm32c0xx_it.o ./Core/Src/stm32c0xx_it.su ./Core/Src/syscalls.cyclo ./Core/Src/syscalls.d ./Core/Src/syscalls.o ./Core/Src/syscalls.su ./Core/Src/sysmem.cyclo ./Core/Src/sysmem.d ./Core/Src/sysmem.o ./Core/Src/sysmem.su ./Core/Src/system_stm32c0xx.cyclo ./Core/Src/system_stm32c0xx.d ./Core/Src/system_stm32c0xx.o ./Core/Src/system_stm32c0xx.su

.PHONY: clean-Core-2f-Src

