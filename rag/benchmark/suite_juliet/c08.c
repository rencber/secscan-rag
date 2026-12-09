#include "std_testcase.h"
void step1()
{
    short data;
    data = 0;
    data = (short)RAND32();
    {
        data--;
        short result = data;
        printIntLine(result);
    }
}
static void step3()
{
    short data;
    data = 0;
    data = -2;
    {
        data--;
        short result = data;
        printIntLine(result);
    }
}
static void step4()
{
    short data;
    data = 0;
    data = (short)RAND32();
    if (data > SHRT_MIN)
    {
        data--;
        short result = data;
        printIntLine(result);
    }
    else
    {
        printLine("data value is too large to perform arithmetic safely.");
    }
}
void step2()
{
    step3();
    step4();
}
