#include "unity.h"
#include "page_buffer.h"

void setUp(void)
{
}

void tearDown(void)
{
}

/**
 * @tc UT-BUF-001
 * @req REQ-SRS-002
 * @brief Verify flash page index wraps to 0 when reaching max_size without out-of-bounds access.
 */
void test_getFlashPage_wraps_around_after_full_buffer(void)
{
    FlashPage_t* firstPage = NULL;
    FlashPage_t* currentPage = NULL;

    ErrorStatus status = getFlashPage(&firstPage);
    TEST_ASSERT_EQUAL(SUCCESS, status);
    TEST_ASSERT_NOT_NULL(firstPage);

    for (uint8_t i = 1; i < PAGE_BUFFER_SIZE; i++)
    {
        status = getFlashPage(&currentPage);
        TEST_ASSERT_EQUAL(SUCCESS, status);
        TEST_ASSERT_NOT_EQUAL(firstPage, currentPage);
    }

    status = getFlashPage(&currentPage);
    TEST_ASSERT_EQUAL(SUCCESS, status);
    TEST_ASSERT_EQUAL_PTR(firstPage, currentPage);
}
