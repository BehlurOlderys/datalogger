# Software Verification Report (SVR)

**Overall Verification Verdict:** `PASS` (1/1 HIL tests passed)

## 1. Verification Baseline & Environment

| Parameter | Value |
| :--- | :--- |
| **Execution Timestamp (UTC)** | `2026-12-16T22:21:37.539872+00:00` |
| **Target MCU** | `stm32c031k4ux` |
| **MCU Silicon UID** | `008500715230500720343859` |
| **Firmware Binary SHA-256** | `e4f34058eafe77fc` |
| **Test Repository Git SHA** | `de4ad95` |
| **Debug Probe UID** | `0670FF303555483043192312` |
| **Host Environment** | `Linux 6.8.0-155-generic` / Python `3.12.3` |

## 2. Static Code Analysis (Cppcheck / MISRA-C)

**Summary:** 561 finding(s) reported by Cppcheck / MISRA-C:2012

| File | Line | Severity | Rule / Check ID | Description |
| :--- | :--- | :--- | :--- | :--- |
| `dataloggerv2mx/stm32/Core/Inc/base.h` | `12` | `information` | `missingInclude` | Include file: "stm32c0xx.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `32` | `style` | `misra-c2012-9.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `4` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `5` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `18` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `19` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `27` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `33` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `34` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `35` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `36` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `4` | `style` | `misra-c2012-17.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `6` | `style` | `misra-c2012-17.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/base.c` | `18` | `style` | `misra-c2012-17.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/bmp388.h` | `12` | `information` | `missingInclude` | Include file: "stm32c0xx.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `4` | `information` | `missingInclude` | Include file: "stm32c0xx.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `100` | `style` | `variableScope` | The scope of the variable 'data' can be reduced. |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `46` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `48` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `49` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `50` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `52` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `53` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `72` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `73` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `80` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `83` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `88` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `92` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `94` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `102` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `25` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `26` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `33` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `90` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/bmp388.c` | `103` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Inc/data_structures.h` | `12` | `information` | `missingInclude` | Include file: "stm32c0xx.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `12` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `17` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `15` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `16` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `17` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `44` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `51` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `16` | `style` | `misra-c2012-14.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `42` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `46` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `53` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `61` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/data_structures.c` | `28` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `16` | `style` | `constParameterPointer` | Parameter 'str' can be declared as pointer to const |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `37` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `23` | `style` | `misra-c2012-11.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `31` | `style` | `misra-c2012-11.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `17` | `style` | `misra-c2012-14.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `24` | `style` | `misra-c2012-14.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `34` | `style` | `misra-c2012-14.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `12` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `12` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `13` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `25` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `26` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `12` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `25` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `18` | `style` | `misra-c2012-17.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `24` | `style` | `misra-c2012-17.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `34` | `style` | `misra-c2012-17.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `8` | `information` | `missingInclude` | Include file: "stm32c0xx.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `28` | `style` | `variableScope` | The scope of the variable 'accSettings' can be reduced. |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `29` | `style` | `variableScope` | The scope of the variable 'angSettings' can be reduced. |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `30` | `style` | `variableScope` | The scope of the variable 'ctrSettings' can be reduced. |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `24` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `24` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `41` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `32` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `46` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `47` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `48` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `50` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `51` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `52` | `style` | `misra-c2012-10.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/lsm6dso.c` | `33` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `30` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_dma.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `31` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_i2c.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `32` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_rcc.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `33` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_bus.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `34` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_system.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `35` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_exti.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `36` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_cortex.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `37` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_utils.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `38` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_pwr.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `39` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_spi.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `40` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_usart.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `41` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_gpio.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/page_buffer.h` | `11` | `information` | `missingInclude` | Include file: "stm32c0xx.h" not found. |
| `dataloggerv2mx/stm32/Core/Inc/mx25l32.h` | `12` | `information` | `missingInclude` | Include file: "stm32c0xx.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `17` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_i2c.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `106` | `style` | `constParameterPointer` | Parameter 'frame' can be declared as pointer to const |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `713` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `721` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `783` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `791` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `799` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `855` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `863` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `986` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `994` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `1002` | `style` | `misra-c2012-7.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `111` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `113` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `129` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `131` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `133` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `135` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `137` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `139` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `141` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `147` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `149` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `151` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `158` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `160` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `163` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `167` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `171` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `175` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `179` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `183` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `190` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `192` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `195` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `202` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `208` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `218` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `261` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `286` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `290` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `297` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `302` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `306` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `310` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `315` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `333` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `357` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `363` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `371` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `373` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `383` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `419` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `435` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `439` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `441` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `443` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `446` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `452` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `460` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `464` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `466` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `468` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `471` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `558` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `563` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `568` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `573` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `578` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `618` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `626` | `style` | `misra-c2012-7.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/lsm6dso.h` | `13` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/mx25l32.h` | `16` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `93` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `94` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `95` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `96` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `97` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `99` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `100` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `101` | `style` | `misra-c2012-8.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `63` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `64` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `65` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `66` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `67` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `70` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `71` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `72` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `73` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `74` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `75` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `76` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `77` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `78` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `79` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `80` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `81` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `68` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `69` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `55` | `style` | `misra-c2012-8.9` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `411` | `style` | `misra-c2012-9.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `300` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `417` | `style` | `misra-c2012-10.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `427` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `428` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `25` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `26` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `187` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `249` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `350` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `351` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `417` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `427` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `428` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `432` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `457` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `641` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `540` | `style` | `misra-c2012-11.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `111` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `113` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `129` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `131` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `133` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `135` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `137` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `139` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `141` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `147` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `149` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `151` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `158` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `160` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `163` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `167` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `171` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `175` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `179` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `183` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `190` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `192` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `195` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `202` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `208` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `218` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `261` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `286` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `290` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `297` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `302` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `306` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `310` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `315` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `333` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `357` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `363` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `371` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `373` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `383` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `419` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `435` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `439` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `441` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `443` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `446` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `452` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `460` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `464` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `466` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `468` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `471` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `558` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `563` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `568` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `573` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `578` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `618` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `626` | `style` | `misra-c2012-11.8` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `555` | `style` | `misra-c2012-12.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `560` | `style` | `misra-c2012-12.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `565` | `style` | `misra-c2012-12.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `570` | `style` | `misra-c2012-12.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `300` | `style` | `misra-c2012-12.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `417` | `style` | `misra-c2012-12.2` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `277` | `style` | `misra-c2012-13.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `349` | `style` | `misra-c2012-15.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `379` | `style` | `misra-c2012-15.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `203` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `212` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `247` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `251` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `255` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `423` | `style` | `misra-c2012-15.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `640` | `style` | `misra-c2012-15.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `340` | `style` | `misra-c2012-16.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `339` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `511` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `512` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `515` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `524` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `525` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `537` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `541` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `543` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `544` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `545` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `546` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `547` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `550` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `551` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `554` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `580` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `589` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `590` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `594` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `597` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `599` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `644` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `660` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `663` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `664` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `668` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `669` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `671` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `674` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `675` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `680` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `681` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `683` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `702` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `704` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `715` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `723` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `726` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `741` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `742` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `743` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `744` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `745` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `746` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `768` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `771` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `773` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `785` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `793` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `801` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `816` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `817` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `818` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `820` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `821` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `841` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `844` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `846` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `857` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `865` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `870` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `872` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `874` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `876` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `878` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `880` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `882` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `884` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `887` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `889` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `891` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `893` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `895` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `897` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `899` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `901` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `904` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `905` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `917` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `918` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `919` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `920` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `921` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `926` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `929` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `945` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `949` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `950` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `952` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `953` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `969` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `970` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `973` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `976` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `979` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `987` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `995` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `1003` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `210` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `215` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `253` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `258` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `360` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `389` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `555` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `560` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `565` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `570` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `675` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `929` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `162` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `166` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `170` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `174` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `178` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `182` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `282` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `283` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `404` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `436` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `461` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `23` | `style` | `misra-c2012-21.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `282` | `style` | `misra-c2012-21.15` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `283` | `style` | `misra-c2012-21.15` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `8` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_i2c.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `11` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `31` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `21` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `34` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `13` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `16` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `19` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `24` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `27` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `32` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `36` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `41` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `45` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `13` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `15` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `16` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `18` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `19` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `21` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `24` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `25` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `27` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `28` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `32` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `34` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `36` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `37` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `41` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `42` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `45` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `46` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `13` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `16` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `19` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `24` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `27` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `32` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `36` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `41` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_i2c.c` | `45` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `2` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_spi.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `5` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `7` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `5` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `6` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `7` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `8` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `5` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mh_spi.c` | `7` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `11` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_gpio.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `12` | `information` | `missingInclude` | Include file: "stm32c0xx_ll_spi.h" not found. |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `101` | `style` | `misra-c2012-2.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `40` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `50` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `51` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `52` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `72` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `73` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `74` | `style` | `misra-c2012-10.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `41` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `42` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `43` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `50` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `51` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `52` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `72` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `73` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `74` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `90` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `37` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `64` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `78` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `95` | `style` | `misra-c2012-15.6` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `32` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `37` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `38` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `53` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `64` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `65` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `76` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `78` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `79` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `81` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `83` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `95` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `96` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `37` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `64` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `78` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `95` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `33` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `54` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `55` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `56` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `57` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `77` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `84` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `86` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `87` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `88` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `92` | `style` | `misra-c2012-17.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/page_buffer.c` | `13` | `style` | `misra-c2012-8.9` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/page_buffer.c` | `10` | `style` | `misra-c2012-8.9` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/page_buffer.c` | `19` | `style` | `misra-c2012-10.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `180` | `style` | `variableScope` | The scope of the variable 'maxSize' can be reduced. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `36` | `style` | `misra-c2012-8.4` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `182` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `183` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `185` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `188` | `style` | `misra-c2012-17.3` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `182` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `183` | `error` | `misra-config` | Because of missing configuration |
| `dataloggerv2mx/stm32/Core/Inc/stm32c0xx_it.h` | `22` | `style` | `misra-c2012-21.1` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `30` | `style` | `unusedFunction` | The function 'sendBytesUartHex' is never used. |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `1016` | `style` | `unusedFunction` | The function 'Error_Handler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `101` | `style` | `unusedFunction` | The function 'mx25l32Erase4kB' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `74` | `style` | `unusedFunction` | The function 'NMI_Handler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `89` | `style` | `unusedFunction` | The function 'HardFault_Handler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `104` | `style` | `unusedFunction` | The function 'SVC_Handler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `117` | `style` | `unusedFunction` | The function 'PendSV_Handler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `130` | `style` | `unusedFunction` | The function 'SysTick_Handler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `151` | `style` | `unusedFunction` | The function 'DMA1_Channel1_IRQHandler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `164` | `style` | `unusedFunction` | The function 'DMA1_Channel2_3_IRQHandler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `177` | `style` | `unusedFunction` | The function 'USART1_IRQHandler' is never used. |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `657` | `style` | `staticFunction` | The function 'SystemClock_Config' should have static linkage since it is not used outside of its translation unit. |
| `dataloggerv2mx/stm32/Core/Inc/data_structures.h` | `19` | `style` | `misra-c2012-2.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `84` | `style` | `misra-c2012-2.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `86` | `style` | `misra-c2012-2.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `88` | `style` | `misra-c2012-2.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Inc/main.h` | `90` | `style` | `misra-c2012-2.5` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/logger.c` | `30` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `74` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `75` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/main.c` | `1016` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/mx25l32.c` | `101` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `74` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `89` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `104` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `117` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `130` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `151` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `164` | `style` | `misra-c2012-8.7` | misra violation |
| `dataloggerv2mx/stm32/Core/Src/stm32c0xx_it.c` | `177` | `style` | `misra-c2012-8.7` | misra violation |
| `nofile` | `0` | `information` | `checkersReport` | Active checkers: 270/389 |

## 3. Software Unit Test Results & Coverage

### Unit Test Execution

**Summary:** 1/1 passed (0 failed, 0 ignored) — Build duration: `0.040s`

| Test File | Test Case | Verdict | Message |
| :--- | :--- | :--- | :--- |
| `test/test_page_buffer.c` | `test_getFlashPage_wraps_around_after_full_buffer` | **PASS** | Nominal |

### Code Coverage Summary

| Source File | Line Coverage | Branch Coverage | Condition (MC/DC) Coverage |
| :--- | :--- | :--- | :--- |
| `Core/Src/base.c` | 0.0% (0/25) | 0.0% (0/8) | 0.0% (0/8) |
| `Core/Src/bmp388.c` | 0.0% (0/75) | 0.0% (0/2) | 0.0% (0/2) |
| `Core/Src/data_structures.c` | 0.0% (0/33) | 0.0% (0/16) | 0.0% (0/16) |
| `Core/Src/logger.c` | 0.0% (0/27) | 0.0% (0/14) | 0.0% (0/14) |
| `Core/Src/lsm6dso.c` | 0.0% (0/23) | 0.0% (0/2) | 0.0% (0/2) |
| `Core/Src/mh_i2c.c` | 0.0% (0/24) | 0.0% (0/22) | 0.0% (0/22) |
| `Core/Src/mh_spi.c` | 0.0% (0/5) | 0.0% (0/4) | 0.0% (0/4) |
| `Core/Src/mx25l32.c` | 0.0% (0/47) | 0.0% (0/12) | 0.0% (0/12) |
| `Core/Src/page_buffer.c` | 100.0% (6/6) | 100.0% (2/2) | 100.0% (2/2) |
| **TOTAL** | **2.3%** (6/265) | **2.4%** (2/82) | **2.4%** (2/82) |

## 4. Hardware-Software Integration Test Results (HIL)

| Test ID | Requirement(s) | Duration (s) | Verdict | Notes / Failure Reason |
| :--- | :--- | :--- | :--- | :--- |
| `IT-HIL-001` | `REQ-SRS-001` | 1.118 | **PASSED** | Nominal |
