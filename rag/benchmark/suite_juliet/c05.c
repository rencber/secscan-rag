#include "std_testcase.h"
void step1()
{
    short data;
    data = 0;
    fscanf (stdin, "%hd", &data);
    {
        short result = data + 1;
        printIntLine(result);
    }
}
static void step3()
{
    short data;
    data = 0;
    data = 2;
    {
        short result = data + 1;
        printIntLine(result);
    }
}
static void step4()
{
    short data;
    data = 0;
    fscanf (stdin, "%hd", &data);
    if (data < SHRT_MAX)
    {
        short result = data + 1;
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
